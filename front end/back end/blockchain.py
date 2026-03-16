import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.current_records = []
        self.new_block(previous_hash='1', proof=100)  # Create the genesis block

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'records': self.current_records,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }
        self.current_records = []
        self.chain.append(block)
        return block

    def add_record(self, record):
        self.current_records.append(record)

    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()