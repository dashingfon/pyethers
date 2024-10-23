from typing import Any, TypedDict, Optional, NotRequired
from collections.abc import Callable
from pathlib import PurePath

# import account from eth_account
# import contract from web3

# from hexbytes import HexBytes
from web3 import Web3


class ContractInfo(TypedDict):
    abi: NotRequired[list[dict]]
    address: str | bytes
    build_path: NotRequired[str | PurePath]


class AccountInfo(TypedDict):
    address: str
    chainId: int


def build_contract_abi_from_foundry_build(path: str | PurePath) -> list[dict]: ...  # type: ignore


def deploy(self, *args, caller: AccountInfo, wait: bool = True) -> Any:
    ...


class Call:

    def __init__(self, contract: ContractInfo, func_name: str):
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, caller: AccountInfo, wait: bool = True) -> Any:
        pass


class Read:

    def __init__(self, contract: ContractInfo, func_name: str):
        self.contract = contract
        self.func = func_name

    def __call__(self, *args, wait: bool = True) -> Any:
        pass


class Event:

    def __init__(self, contract: ContractInfo, func_name: str) -> None:
        self.contract = contract
        self.func = func_name

    def __call__(self) -> Any:
        pass


class Account:
    url: str
    __key: str
    __address: str
    __alias: str

    @property
    def key(self) -> str:
        return self.__key

    @property
    def address(self) -> str:
        return self.__address

    @property
    def alias(self):
        return self.__alias

    @property
    def chainid(self) -> int:
        # fetch the chainId from web3
        return 0

    def load(self, alias: str, path: Optional[str | PurePath] = None):
        ...
        # request password
        # if correct:
        #     set the key and address, alias and chainId

    def save(self, alias: str, key: str, path: Optional[str | PurePath] = None) -> None:
        ...
        # request password
        # request password again and check if its the same with the first
        # encrypt and save to file

    def sign_message(self): ...

    def sign_typed_message(self, typed_message): ...

    def sign_transaction(self): ...

    @classmethod
    def from_info(cls, info: AccountInfo) -> "Account":  # type: ignore
        ...

    def __init__(self, alias: str, url: str):
        self.url = url
        self.__alias = alias

    def __repr__(self):
        pass


class Deployment: ...


class Events: ...


class Contract:

    def __init__(
        self,
        address: str | None = None,
        build_path: Optional[str | PurePath] = None,
        abi: Optional[list[dict]] = None,
    ) -> None:
        if (address is None) and (build_path is None):
            raise ValueError("address and build_path cannot both be None")

        if (build_path is None) and (abi is None):
            raise ValueError("build_path and abi cannot both be None")

        if address:
            self.__address = Web3.to_checksum_address(address)

        self.__build_path = build_path
        self.__abi = abi
        if (abi is None) and build_path:
            self.__abi = build_contract_abi_from_foundry_build(build_path)

    def __getattr__(self, arg) -> Callable[[Any], Any] | None:
        ...
        # check and tell the user if to call the deploy first

    def __repr__(self) -> str:
        return f"Contract(address={self.__address}, build_path={self.__build_path})"

    # check the difference and interaction of class method and __getattr__
    # this infleunces if the from_info method can be implemented

    # optionally use a descriptor for this
    @classmethod
    def deploy(self, *args, caller: AccountInfo, save: bool = False) -> Any:
        ...
        # check if its already deployed

        # if deployed
        # self.__abi = abi
        # self.__address = address
