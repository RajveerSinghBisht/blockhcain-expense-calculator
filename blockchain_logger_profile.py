from web3 import Web3
import hashlib
import time
import json

# =============================================================================
# Blockchain Logger Profiling Version
#
# Purpose:
#   This module is used ONLY for the timing-breakdown experiment requested
#   by Reviewer 31. It measures the individual components of a blockchain
#   logging operation without affecting the original implementation used for
#   the main experimental evaluation.
#
# Measured components:
#   1. Local file writing
#   2. SHA-256 hash generation
#   3. Transaction submission
#   4. Transaction confirmation waiting
#
# NOTE:
#   Smart-contract execution cannot be measured independently because Web3.py
#   exposes only the time until the transaction receipt is returned. Therefore,
#   smart-contract execution is included within the confirmation-wait interval.
# =============================================================================


# =============================================================================
# Connect to Ganache
# =============================================================================

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

if not w3.is_connected():
    raise ConnectionError(
        "Cannot connect to Ganache. Make sure it is running on port 7545."
    )

print(f"Connected to Ganache | Chain ID: {w3.eth.chain_id}")

account = w3.eth.accounts[0]


# =============================================================================
# Load deployed contract
# =============================================================================

try:
    with open("contract_config.json", "r") as f:
        config = json.load(f)
except FileNotFoundError:
    raise FileNotFoundError(
        "contract_config.json not found. "
        "Run deploy_contract.py first."
    )

contract = w3.eth.contract(
    address=config["contract_address"],
    abi=config["abi"]
)

# Verify contract exists
code = w3.eth.get_code(config["contract_address"])

if code in (b"", b"\x00"):
    raise RuntimeError(
        "No deployed contract found. "
        "Run deploy_contract.py again."
    )


LOG_FILE = "blockchain_profile.log"


# =============================================================================
# Helper
# =============================================================================

def hash_log(log: str) -> str:
    """Return SHA-256 hash of a log entry."""
    return hashlib.sha256(log.encode()).hexdigest()


# =============================================================================
# Profiled Write Operation
# =============================================================================

def write_log_profile(message: str):
    """
    Perform one blockchain logging operation while measuring
    the latency of each individual component.

    Returns
    -------
    dict
        {
            local_write,
            hash_generation,
            transaction_submission,
            confirmation_wait,
            total_latency,
            gas_used
        }
    """

    # -------------------------------------------------------------------------
    # Overall timer
    # -------------------------------------------------------------------------

    overall_start = time.perf_counter()

    # Build log entry (excluded from component timings)
    log_entry = f"{time.time()} - {message}"

    # -------------------------------------------------------------------------
    # 1. Local file write
    # -------------------------------------------------------------------------

    start = time.perf_counter()

    with open(LOG_FILE, "a") as f:
        f.write(log_entry + "\n")

    end = time.perf_counter()

    local_write_time = end - start

    # -------------------------------------------------------------------------
    # 2. SHA-256 hash generation
    # -------------------------------------------------------------------------

    start = time.perf_counter()

    log_hash = hash_log(log_entry)

    end = time.perf_counter()

    hash_generation_time = end - start

    # -------------------------------------------------------------------------
    # 3. Transaction submission
    #
    # Measures only the RPC call returning the transaction hash.
    # Blockchain execution has NOT completed yet.
    # -------------------------------------------------------------------------

    start = time.perf_counter()

    tx = contract.functions.storeHash(log_hash).transact(
        {"from": account}
    )

    end = time.perf_counter()

    transaction_submission_time = end - start

    # -------------------------------------------------------------------------
    # 4. Confirmation waiting
    #
    # Includes:
    #   - Ganache mining
    #   - Smart-contract execution
    #   - Receipt generation
    #
    # Web3.py does not expose these individually.
    # -------------------------------------------------------------------------

    start = time.perf_counter()

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    end = time.perf_counter()

    confirmation_wait_time = end - start

    # -------------------------------------------------------------------------
    # Overall latency
    # -------------------------------------------------------------------------

    overall_end = time.perf_counter()

    total_latency = overall_end - overall_start

    # -------------------------------------------------------------------------
    # Return component timings
    # -------------------------------------------------------------------------

    return {
        "local_write": local_write_time,
        "hash_generation": hash_generation_time,
        "transaction_submission": transaction_submission_time,
        "confirmation_wait": confirmation_wait_time,
        "total_latency": total_latency,
        "gas_used": receipt.gasUsed
    }