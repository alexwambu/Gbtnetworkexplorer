from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from web3 import Web3
import os

app = FastAPI()

RPC_URL = os.getenv("RPC_URL", "https://gbtnetwork-1989.created.app")
w3 = Web3(Web3.HTTPProvider(RPC_URL))

@app.get("/")
async def home():
    latest_block = w3.eth.block_number
    return {
        "status": "GBT Explorer Online",
        "chain_id": w3.eth.chain_id,
        "latest_block": latest_block
    }

@app.get("/block/{block_number}")
async def get_block(block_number: int):
    try:
        block = w3.eth.get_block(block_number)
        return {
            "blockNumber": block.number,
            "hash": block.hash.hex(),
            "timestamp": block.timestamp,
            "tx_count": len(block.transactions)
        }
    except Exception as e:
        return {"error": str(e)}

@app.get("/tx/{tx_hash}")
async def get_transaction(tx_hash: str):
    try:
        tx = w3.eth.get_transaction(tx_hash)
        return {
            "from": tx['from'],
            "to": tx['to'],
            "value": w3.from_wei(tx['value'], 'ether'),
            "gas": tx['gas'],
            "hash": tx['hash'].hex()
        }
    except Exception as e:
        return {"error": str(e)}

@app.get("/token")
async def token_info():
    token_address = "0x742d35Cc891c4F8ECa9B7a0A0f7f4e5e5C5D5E5A"
    abi = [
        {"constant": True, "inputs": [], "name": "name", "outputs": [{"name":"","type":"string"}], "type": "function"},
        {"constant": True, "inputs": [], "name": "symbol", "outputs": [{"name":"","type":"string"}], "type": "function"},
        {"constant": True, "inputs": [], "name": "decimals", "outputs": [{"name":"","type":"uint8"}], "type": "function"},
        {"constant": True, "inputs": [{"name":"_owner","type":"address"}], "name": "balanceOf", "outputs": [{"name":"balance","type":"uint256"}], "type": "function"}
    ]
    contract = w3.eth.contract(address=token_address, abi=abi)
    name = contract.functions.name().call()
    symbol = contract.functions.symbol().call()
    decimals = contract.functions.decimals().call()
    return {"token": name, "symbol": symbol, "decimals": decimals}
