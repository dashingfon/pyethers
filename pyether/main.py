
import os
import subprocess
from hexbytes import HexBytes
from web3 import Web3, AsyncWeb3
from dotenv import load_dotenv


load_dotenv()


class Blockchain:
    def __init__(self, url: str):
        self.url = url


class DevBlockchain:
    def __init__(self, url: str):
        self.source = url
        self.url = "http://127.0.0.1:8545/"
        # self.url = url

    def __enter__(self):
        self.fork = subprocess.Popen(["anvil", "-f", self.source, "--silent"])
        print(
            f"""
------------------------------------------------------------------

        Starting Forked Development Chain on {self.url}

------------------------------------------------------------------

"""
        )

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_val:
            print(f"{exc_type}")
            print(f"{exc_val}")
            print(f"{exc_tb}")
        self.fork.terminate()
        self.fork.wait()
        print(
            f"""
------------------------------------------------------------------

        Terminated Development Server of {self.url}

------------------------------------------------------------------

"""
        )

class Contract:
    def __init__(self, address: str, abi: list):
        self.address = address
        self.abi = abi

    def __repr__(self):
        return f"Contract(address={self.address}, abi={self.abi})"


def get_w3(url: str = "http://127.0.0.1:8545/") -> Web3:
    w3 = Web3(Web3.HTTPProvider(url))
    return w3


def read(token: Contract, chain: Blockchain | DevBlockchain, func_name: str, *args):
    w3 = get_w3(url=chain.url)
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
    smart_contract: Contract, chain: Blockchain | DevBlockchain, alias: str, func_name: str, wait: bool, **kwargs
) -> str | None:
    w3 = get_w3(url=chain.url)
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
    import json

    with open("abi/factory_abi.json", "r") as f:
        factory_abi = json.load(f)

    contract = Contract(
        address="0x56f193F1Ed2EDfC0cccd21aa673c975923F34791",
        abi=factory_abi,
    )
    r = "https://rpc.ankr.com/eth_sepolia/dcc9edef393fa39ae351af62292e3346943d0471886d8fa9a0c42432e2f6fd3a"
    chain_pp = DevBlockchain(url="https://rpc.ankr.com/eth_sepolia/dcc9edef393fa39ae351af62292e3346943d0471886d8fa9a0c42432e2f6fd3a")
    # chain = Blockchain(url="http://127.0.0.1:8545/")
    # with chain:
    #     alias = "play"
    #     func_name = "owner"

    #     call(
    #         smart_contract=contract,
    #         chain=chain,
    #         alias=alias,
    #         func_name=func_name,
    #         wait=True,
    #     )

    with chain_pp:
        r = read(
            token=contract,
            chain=chain_pp,
            func_name="owner",
        )
        print(r)
        print("testing")
