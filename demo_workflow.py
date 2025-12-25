#!/usr/bin/env python3
"""
Complete Workflow Example: XAI + Blockchain Document Verification
This script demonstrates the full integration for your thesis
"""

import json
import time
from blockchain_connector import BlockchainConnector


class DocumentVerificationSystem:
    """
    Integrated system combining XAI analysis with blockchain storage
    """
    
    def __init__(self):
        """Initialize the blockchain connector"""
        print("🚀 Initializing Document Verification System...")
        print("=" * 70)
        self.bc = BlockchainConnector()
        print("=" * 70)
        print()
    
    def simulate_xai_analysis(self, document_name):
        """
        Simulates XAI analysis of a document
        Replace this with your actual XAI analysis code
        """
        print(f"🤖 Running XAI Analysis on: {document_name}")
        print("-" * 70)
        
        # Simulate processing time
        time.sleep(1)
        
        # Simulated XAI results
        # TODO: Replace with your actual XAI module results
        xai_results = {
            "document_name": document_name,
            "features_analyzed": [
                "text_density",
                "formatting_consistency", 
                "metadata_integrity",
                "writing_style",
                "reference_patterns"
            ],
            "confidence_score": 88.5,
            "authenticity_level": "high",
            "risk_factors": ["none detected"],
            "explanation": f"Document '{document_name}' shows strong indicators of authenticity. "
                          "Text patterns, formatting, and metadata are consistent with genuine documents.",
            "timestamp": time.time()
        }
        
        print(f"✅ XAI Analysis Complete!")
        print(f"   Confidence: {xai_results['confidence_score']}%")
        print(f"   Authenticity: {xai_results['authenticity_level']}")
        print()
        
        return xai_results
    
    def verify_document(self, document_name, document_content):
        """
        Complete workflow: Register → Analyze → Verify → Store on Blockchain
        
        Args:
            document_name: Name of the document
            document_content: Content of the document (for hashing)
            
        Returns:
            Complete verification result from blockchain
        """
        print(f"\n{'='*70}")
        print(f"📄 VERIFYING DOCUMENT: {document_name}")
        print(f"{'='*70}\n")
        
        # STEP 1: Register document on blockchain
        print("STEP 1: Registering document on blockchain...")
        print("-" * 70)
        registration_result = self.bc.register_document(
            document_name=document_name,
            content=document_content
        )
        
        if not registration_result['success']:
            print("❌ Document registration failed!")
            return None
        
        doc_hash = registration_result['document_hash']
        print(f"✅ Document registered!")
        print(f"   Hash: {doc_hash}")
        print(f"   Block: #{registration_result['block_number']}")
        print()
        
        # STEP 2: Run XAI analysis
        print("STEP 2: Performing XAI analysis...")
        print("-" * 70)
        xai_results = self.simulate_xai_analysis(document_name)
        
        # STEP 3: Store XAI analysis on blockchain
        print("STEP 3: Storing XAI analysis on blockchain...")
        print("-" * 70)
        analysis_result = self.bc.add_xai_analysis(doc_hash, xai_results)
        
        if not analysis_result['success']:
            print("❌ Failed to store XAI analysis!")
            return None
        
        print(f"✅ XAI analysis stored on blockchain!")
        print(f"   Block: #{analysis_result['block_number']}")
        print()
        
        # STEP 4: Make verification decision
        print("STEP 4: Recording verification decision...")
        print("-" * 70)
        
        # Verification logic based on XAI confidence
        confidence = xai_results['confidence_score']
        is_verified = confidence >= 70  # Threshold: 70%
        
        if confidence >= 90:
            status = "verified_high_confidence"
        elif confidence >= 70:
            status = "verified"
        elif confidence >= 50:
            status = "suspicious"
        else:
            status = "rejected"
        
        verification_result = self.bc.verify_document(
            document_hash=doc_hash,
            is_verified=is_verified,
            verification_status=status,
            confidence_score=int(confidence)
        )
        
        if not verification_result['success']:
            print("❌ Failed to record verification!")
            return None
        
        print(f"✅ Verification recorded on blockchain!")
        print(f"   Block: #{verification_result['block_number']}")
        print()
        
        # STEP 5: Retrieve complete record from blockchain
        print("STEP 5: Retrieving final verification record...")
        print("-" * 70)
        final_record = self.bc.get_document(doc_hash)
        
        print("✅ Complete verification record retrieved!")
        print()
        
        # Display summary
        self.display_verification_summary(final_record)
        
        return final_record
    
    def display_verification_summary(self, record):
        """Display a formatted summary of the verification"""
        print("=" * 70)
        print("📋 VERIFICATION SUMMARY")
        print("=" * 70)
        print(f"Document Name: {record['document_name']}")
        print(f"Document Hash: {record['document_hash'][:16]}...")
        print(f"Status: {record['verification_status'].upper()}")
        print(f"Verified: {'✅ YES' if record['is_verified'] else '❌ NO'}")
        print(f"Confidence Score: {record['confidence_score']}%")
        print(f"Uploader: {record['uploader'][:16]}...")
        print(f"Timestamp: {time.ctime(record['timestamp'])}")
        
        if record['xai_analysis']:
            print(f"\n🤖 XAI Analysis:")
            print(f"   Features: {', '.join(record['xai_analysis'].get('features_analyzed', []))}")
            print(f"   Authenticity: {record['xai_analysis'].get('authenticity_level', 'N/A')}")
            print(f"   Explanation: {record['xai_analysis'].get('explanation', 'N/A')}")
        
        print("=" * 70)
        print()
    
    def get_system_statistics(self):
        """Get overall system statistics"""
        total_docs = self.bc.get_total_documents()
        
        print("\n" + "=" * 70)
        print("📊 SYSTEM STATISTICS")
        print("=" * 70)
        print(f"Total Documents Verified: {total_docs}")
        print(f"Blockchain Network: Local Hardhat Network")
        print(f"Contract Address: {self.bc.contract_address}")
        print("=" * 70)
        print()


def main():
    """Main function demonstrating the complete workflow"""
    print("\n" + "🎓" * 35)
    print("   THESIS DEMONSTRATION: XAI + BLOCKCHAIN DOCUMENT VERIFICATION")
    print("   A Hybrid Framework for Transparent Digital Document Verification")
    print("🎓" * 35 + "\n")
    
    # Initialize system
    system = DocumentVerificationSystem()
    
    # Example documents to verify
    test_documents = [
        {
            "name": "research_paper_2024.pdf",
            "content": "This is a sample research paper with proper formatting and citations..."
        },
        {
            "name": "thesis_chapter_1.docx",
            "content": "Chapter 1: Introduction to Explainable AI and Blockchain Integration..."
        },
        {
            "name": "conference_paper.pdf",
            "content": "Abstract: This paper presents a novel approach to document verification..."
        }
    ]
    
    # Verify each document
    results = []
    for i, doc in enumerate(test_documents, 1):
        print(f"\n{'#'*70}")
        print(f"# DOCUMENT {i} of {len(test_documents)}")
        print(f"{'#'*70}")
        
        result = system.verify_document(doc['name'], doc['content'])
        results.append(result)
        
        if i < len(test_documents):
            print("\n⏳ Preparing next document...\n")
            time.sleep(2)
    
    # Display system statistics
    system.get_system_statistics()
    
    # Final summary
    print("\n" + "🎉" * 35)
    print(f"   ✅ SUCCESSFULLY VERIFIED {len(results)} DOCUMENTS")
    print(f"   All records are now immutably stored on the blockchain!")
    print("🎉" * 35 + "\n")
    
    print("💡 TIP: You can retrieve any document's verification history anytime using its hash!")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()
