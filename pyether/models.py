from typing import Any
from collections.abc import Callable
from pathlib import PurePath
# import Web3
# import encryptor

class Call:

    def abi(self) -> dict:
        ...

    def __init__(self, contract: "Contract", func_name: str):
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, caller: "Account", wait: bool = True):
        pass


class Read:

    def abi(self) -> dict:
        ...

    def __init__(self, contract: "Contract", func_name: str):
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, caller: "Account", wait: bool = True):
        pass


class Deploy:
    def __init__(self, contract: "Contract"):
        self.contract = contract
    
    def __call__(self, *args, caller: "Account"):
        pass


class Event:
    ...

class Account:
    def address(self) -> str:
        return ""

    def chainid(self) -> int:
        return 0
    
    def __init__(self, alias: str, url: str):
        self.chain = ""
        self.url = url


class Contract:

    def __init__(self, address: str | None = None, build_path: str | PurePath | None = None, abi: list[dict] | None = None) -> None:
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
    
    def deploy(self, *args, caller: Account) -> Any:
        ...
        # set the just deployed address

    def __getattr__(self, arg) -> Callable[[Any], Any]:
        ...

    def state_change(self, func_name: str) -> bool:
        return False

    @staticmethod
    def getABI(build_path: str | PurePath) -> list[dict]:
        return []
    
    def check_args(self):
        ...
