"""
Blockchain Connector for Document Verification
Connects Python XAI module with Ethereum smart contract
For thesis: "A Hybrid Framework Using Explainable AI and Blockchain for Transparent Digital Document Verification"
"""

import json
import hashlib
from web3 import Web3
from pathlib import Path


class BlockchainConnector:
    """
    Manages interaction between Python application and DocumentVerification smart contract
    """
    
    def __init__(self, provider_url="http://127.0.0.1:8545", config_path="block_chain/deployment-info.json"):
        """
        Initialize blockchain connection
        
        Args:
            provider_url: URL of the blockchain node (default: local Hardhat node)
            config_path: Path to deployment configuration file
        """
        # Connect to blockchain
        self.w3 = Web3(Web3.HTTPProvider(provider_url))
        
        # Check connection
        if not self.w3.is_connected():
            raise ConnectionError(f"Failed to connect to blockchain at {provider_url}")
        
        print(f"✅ Connected to blockchain at {provider_url}")
        print(f"📊 Chain ID: {self.w3.eth.chain_id}")
        
        # Load contract configuration
        self.load_contract(config_path)
        
        # Set default account (first account from Hardhat)
        if len(self.w3.eth.accounts) > 0:
            self.w3.eth.default_account = self.w3.eth.accounts[0]
            print(f"👤 Using account: {self.w3.eth.default_account}")
        
    def load_contract(self, config_path):
        """
        Load smart contract ABI and address
        
        Args:
            config_path: Path to deployment configuration
        """
        # Load deployment info
        with open(config_path, 'r') as f:
            deployment_info = json.load(f)
        
        self.contract_address = deployment_info['contractAddress']
        print(f"📍 Contract Address: {self.contract_address}")
        
        # Load contract ABI from compiled artifacts
        artifact_path = "block_chain/artifacts/contracts/DocumentVerification.sol/DocumentVerification.json"
        with open(artifact_path, 'r') as f:
            contract_json = json.load(f)
            self.contract_abi = contract_json['abi']
        
        # Create contract instance
        self.contract = self.w3.eth.contract(
            address=self.contract_address,
            abi=self.contract_abi
        )
        
        print("✅ Smart contract loaded successfully")
    
    def hash_document(self, file_path=None, content=None):
        """
        Generate SHA-256 hash of document
        
        Args:
            file_path: Path to document file (optional)
            content: Document content as bytes/string (optional)
            
        Returns:
            bytes32 hash of the document
        """
        if file_path:
            with open(file_path, 'rb') as f:
                content = f.read()
        elif isinstance(content, str):
            content = content.encode('utf-8')
        
        if content is None:
            raise ValueError("Either file_path or content must be provided")
        
        # Generate SHA-256 hash
        hash_object = hashlib.sha256(content)
        document_hash = '0x' + hash_object.hexdigest()
        
        return document_hash
    
    def register_document(self, document_name, file_path=None, content=None):
        """
        Register a new document on the blockchain
        
        Args:
            document_name: Name of the document
            file_path: Path to document file (optional)
            content: Document content (optional)
            
        Returns:
            Transaction receipt and document hash
        """
        # Generate document hash
        doc_hash = self.hash_document(file_path, content)
        
        print(f"📄 Registering document: {document_name}")
        print(f"🔑 Document Hash: {doc_hash}")
        
        # Call smart contract
        tx_hash = self.contract.functions.registerDocument(
            Web3.to_bytes(hexstr=doc_hash),
            document_name
        ).transact()
        
        # Wait for transaction confirmation
        tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if tx_receipt['status'] == 1:
            print(f"✅ Document registered successfully!")
            print(f"⛓️  Transaction Hash: {tx_hash.hex()}")
            print(f"📦 Block Number: {tx_receipt['blockNumber']}")
        else:
            print(f"❌ Transaction failed!")
        
        return {
            'success': tx_receipt['status'] == 1,
            'document_hash': doc_hash,
            'tx_hash': tx_hash.hex(),
            'block_number': tx_receipt['blockNumber']
        }
    
    def add_xai_analysis(self, document_hash, xai_results):
        """
        Add XAI analysis results to a document
        
        Args:
            document_hash: Hash of the document (0x prefixed hex string)
            xai_results: Dictionary containing XAI analysis results
            
        Returns:
            Transaction receipt
        """
        # Convert XAI results to JSON string
        xai_json = json.dumps(xai_results)
        
        print(f"🤖 Adding XAI analysis for document: {document_hash[:10]}...")
        
        # Call smart contract
        tx_hash = self.contract.functions.addXAIAnalysis(
            Web3.to_bytes(hexstr=document_hash),
            xai_json
        ).transact()
        
        # Wait for confirmation
        tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if tx_receipt['status'] == 1:
            print(f"✅ XAI analysis added successfully!")
        else:
            print(f"❌ Transaction failed!")
        
        return {
            'success': tx_receipt['status'] == 1,
            'tx_hash': tx_hash.hex(),
            'block_number': tx_receipt['blockNumber']
        }
    
    def verify_document(self, document_hash, is_verified, verification_status, confidence_score):
        """
        Verify a document with XAI confidence score
        
        Args:
            document_hash: Hash of the document
            is_verified: Boolean verification result
            verification_status: Status string ("verified", "rejected", etc.)
            confidence_score: Confidence score from XAI (0-100)
            
        Returns:
            Transaction receipt
        """
        print(f"✅ Verifying document: {document_hash[:10]}...")
        print(f"📊 Status: {verification_status}, Confidence: {confidence_score}%")
        
        # Call smart contract
        tx_hash = self.contract.functions.verifyDocument(
            Web3.to_bytes(hexstr=document_hash),
            is_verified,
            verification_status,
            int(confidence_score)
        ).transact()
        
        # Wait for confirmation
        tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if tx_receipt['status'] == 1:
            print(f"✅ Document verification recorded on blockchain!")
        else:
            print(f"❌ Transaction failed!")
        
        return {
            'success': tx_receipt['status'] == 1,
            'tx_hash': tx_hash.hex(),
            'block_number': tx_receipt['blockNumber']
        }
    
    def get_document(self, document_hash):
        """
        Retrieve document details from blockchain
        
        Args:
            document_hash: Hash of the document
            
        Returns:
            Dictionary with document details
        """
        # Call smart contract view function
        result = self.contract.functions.getDocument(
            Web3.to_bytes(hexstr=document_hash)
        ).call()
        
        # Parse XAI analysis JSON if present
        xai_analysis = json.loads(result[5]) if result[5] else None
        
        return {
            'document_hash': Web3.to_hex(result[0]),
            'document_name': result[1],
            'uploader': result[2],
            'timestamp': result[3],
            'is_verified': result[4],
            'xai_analysis': xai_analysis,
            'verification_status': result[6],
            'confidence_score': result[7]
        }
    
    def document_exists(self, document_hash):
        """
        Check if a document exists on the blockchain
        
        Args:
            document_hash: Hash of the document
            
        Returns:
            Boolean indicating if document exists
        """
        return self.contract.functions.documentExists(
            Web3.to_bytes(hexstr=document_hash)
        ).call()
    
    def get_total_documents(self):
        """
        Get total number of registered documents
        
        Returns:
            Integer count of documents
        """
        return self.contract.functions.getTotalDocuments().call()
    
    def get_verification_status(self, document_hash):
        """
        Get verification status of a document
        
        Args:
            document_hash: Hash of the document
            
        Returns:
            Dictionary with verification details
        """
        result = self.contract.functions.getVerificationStatus(
            Web3.to_bytes(hexstr=document_hash)
        ).call()
        
        return {
            'is_verified': result[0],
            'verification_status': result[1],
            'confidence_score': result[2]
        }


# Example usage and testing
if __name__ == "__main__":
    print("=" * 60)
    print("🔗 Blockchain Document Verification System")
    print("=" * 60)
    print()
    
    try:
        # Initialize blockchain connector
        bc = BlockchainConnector()
        print()
        
        # Example: Register a document
        print("📝 EXAMPLE: Registering a test document...")
        print("-" * 60)
        result = bc.register_document(
            document_name="test_thesis_document.pdf",
            content="This is a test document for blockchain verification"
        )
        doc_hash = result['document_hash']
        print()
        
        # Example: Add XAI analysis
        print("🤖 EXAMPLE: Adding XAI analysis...")
        print("-" * 60)
        xai_results = {
            "features": ["text_density", "formatting", "metadata"],
            "confidence": 87.5,
            "authenticity": "high",
            "analysis": "Document shows characteristics of authentic academic work"
        }
        bc.add_xai_analysis(doc_hash, xai_results)
        print()
        
        # Example: Verify document
        print("✅ EXAMPLE: Verifying document...")
        print("-" * 60)
        bc.verify_document(
            document_hash=doc_hash,
            is_verified=True,
            verification_status="verified",
            confidence_score=87
        )
        print()
        
        # Example: Retrieve document
        print("📖 EXAMPLE: Retrieving document details...")
        print("-" * 60)
        doc_details = bc.get_document(doc_hash)
        print(json.dumps(doc_details, indent=2, default=str))
        print()
        
        # Example: Get total documents
        print(f"📊 Total documents on blockchain: {bc.get_total_documents()}")
        print()
        
        print("=" * 60)
        print("✅ All examples completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
