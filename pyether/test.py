"""module handling profiling addresses and executing blockchain transactions"""

import re
import os
import time
import asyncio
import logging
import json
from typing import Coroutine, Any

from hexbytes import HexBytes
from dotenv import load_dotenv
from web3 import AsyncWeb3, Web3
from web3.types import TxReceipt
from web3.contract.contract import Contract as Web3Contract

load_dotenv()


class Chain:
    def __init__(self, rpc_url: str):
        self.rpc_url = rpc_url


class Contract:
    def __init__(self, chain: Chain, abi: list[dict], address: str):
        self.chain = chain
        self.abi = abi
        self.address = address


def get_w3(url: str = "http://127.0.0.1:8545/") -> Web3:
    w3 = Web3(Web3.HTTPProvider(url))
    return w3


def read(token: Contract, func_name: str, *args):
    w3 = get_w3(url=token.chain.rpc_url)
    # contract: Web3Contract = w3.eth.contract(abi=token.abi, address=token.checksum)  # type: ignore
    contract = w3.eth.contract(abi=token.abi, address=token.address)  # type: ignore
    contract_function = contract.functions[func_name]

    return contract_function(*args).call()


def get_contract_args(abi: list[dict], fn_name: str, **kwargs) -> list:
    args = []
    for input_ in abi:
        if input_["type"] != "function" or input_["name"] != fn_name:
            continue
        for inp in input_["inputs"]:
            arg = ""
            if inp["name"] not in kwargs:
                arguments = [inp["name"] for inp in input_["inputs"]]
                raise ValueError(f"incomplete argument, expected {arguments}")
            elif inp["internalType"] == "address":
                arg = Web3.to_checksum_address(kwargs[inp["name"]])
            else:
                arg = kwargs[inp["name"]]
            args.append(arg)

    return args


async def wait_for_transcation(tx_hash: str | HexBytes, w3: AsyncWeb3):
    if isinstance(tx_hash, str):
        tx_hash = HexBytes.fromhex(tx_hash[2:])
    return w3.eth.wait_for_transaction_receipt(tx_hash)


def call(
    smart_contract: Contract, alias: str, func_name: str, wait: bool, **kwargs
) -> str | None:
    w3 = get_w3(url=smart_contract.chain.rpc_url)
    private_key = os.environ.get(alias, "")
    if private_key:
        user = w3.eth.account.from_key(private_key)
        nonce = w3.eth.get_transaction_count(user.address)
        w3.eth.chain_id
        # contract = w3.eth.contract(abi=smart_contract.abi, address=smart_contract.checksum)  # type: ignore
        contract = w3.eth.contract(abi=smart_contract.abi, address=smart_contract.address)  # type: ignore
        contract_args = get_contract_args(smart_contract.abi, func_name, **kwargs)
        contract_function = contract.functions[func_name]
        contract_tx = contract_function(*contract_args).build_transaction(
            {"chainId": w3.eth.chain_id, "nonce": nonce, "from": user.address}
        )
        signed_contract_tx = w3.eth.account.sign_transaction(
            contract_tx, private_key=private_key
        )
        tx_hash = w3.eth.send_raw_transaction(signed_contract_tx.raw_transaction)
        if wait:
            w3.eth.wait_for_transaction_receipt(tx_hash)
        return tx_hash.hex()
    return None


if __name__ == "__main__":
    with open("pyether\\abi.json", "r") as f:
        abi = json.load(f)
    chain = Chain("https://sepolia-rollup.arbitrum.io/rpc")
    contract = Contract(chain, abi, "0x85FeD8eF8F6bD3D287B030781E175e1fC7ec6ef3")

    val = read(contract, "balanceOf", "0xC416De63E0fcA9b9d995BB58595b7E10FbB40578")
    print(val)
    tx = call(
        contract,
        "Alpha",
        "mint",
        True,
        account=Web3.to_checksum_address("0xc6f2FeF5bbcDBDc284b1657db01c202B76513aB1"),
        amount=int(100e20),
    )
    print(tx)
