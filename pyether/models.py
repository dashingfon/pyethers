from typing import Any, Protocol, TypeVar, TypedDict, Optional
from collections.abc import Callable
from pathlib import PurePath

# import account from eth_account
# import contract from web3

# from hexbytes import HexBytes
# import Web3

T = TypeVar("T", bound="ContractProtocol")

class AccountProtocol(Protocol):

    def address(self) -> str:
        ...

    def chainid(self) -> int:
        ...

    def load(self, alias: str) -> str:
        ...


class ContractProtocol(Protocol):
    _address: str

    def abi(self) -> dict:
        ...

    def address(self) -> str:
        ...


def deploy():
    ...

class Call:

    def __init__(self, contract: ContractProtocol, func_name: str):
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, caller: AccountProtocol, wait: bool = True):
        pass


class Read:

    def __init__(self, contract: ContractProtocol, func_name: str) -> None:
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, wait: bool = True) -> Any:
        pass


class Event:

    def __init__(self, contract: ContractProtocol, func_name: str) -> None:
        self.contract = contract
        self.func = func_name

    def __call__(self):
        pass

class Account:
    def address(self) -> str:
        return ""

    def chainid(self) -> int:
        return 0
    
    def load(self, alias: str, path: Optional[str | PurePath] = None) -> str:
        # request password
        ...
    
    def save(self, alias: str, key: str, path: Optional[str | PurePath] = None) -> str:
        # request password
        # request password again and check if its the same with the first
        ...

    def sign_message(self):
        ...

    @staticmethod
    def encode_structured_data(data):
        ...

    def sign_typed_message(self, typed_message):
        ...

    def __init__(self, alias: str, url: str):
        self.chain = ""
        self.url = url


class Contract:

    def __init__(self, address: str | None = None, build_path: Optional[str | PurePath] = None, abi: Optional[list[dict]] = None) -> None:
        if (address is None) and (build_path is None):
            raise ValueError("address and build_path cannot be None")
        
        if (build_path is None) and (abi is None):
            raise ValueError("build_path and abi cannot be None")
        
        self.address_lower = address
        if address is not None:
            # Web3.to_checksum_address(self.address_lower)
            self.address_lower = address.lower()

        self.interface = abi
        self.build_path = build_path
    
    def address(self) -> str:
        if self.address_lower is None:
            return ""
        return Web3.to_checksum_address(self.address_lower)
    
    def abi(self) -> list[dict]:
        if self.build_path is not None:
            return Contract.getABI(self.build_path)
        return self.interface
    
    def deploy(self, *args, caller: AccountProtocol, save: bool = False) -> Any:
        ...
        # check if its already deployed
        # if deployed return the address

    def __getattr__(self, arg) -> Callable[[Any], Any]:
        ...

    def state_change(self, func_name: str) -> bool:
        return False

    @staticmethod
    def getABI(build_path: str | PurePath) -> list[dict]:
        return []
    
    def check_args(self):
        ...
