import os
import sys
# CORRECTED IMPORT: Only importing the functions that now exist in bedrock_utils.py
from bedrock_utils import retrieve_and_generate, valid_prompt

def run_app():
    """
    Main conversational loop for the Intelligent Document Querying System.
    """
    print("-" * 50)
    print("🤖 Welcome to the Intelligent Document Querying System.")
    print("💡 Ask questions about heavy machinery specifications.")
    print("🚪 Type 'exit' to quit.")
    print("-" * 50)

    # Main loop to accept user input
    while True:
        try:
            user_input = input("\nAsk a question: ").strip()

            if user_input.lower() == 'exit':
                print("Goodbye!")
                break
            
            if not user_input:
                continue

            # --- RAG Call ---
            # Call the single function that handles prompt validation, 
            # retrieval, and generation.
            response = retrieve_and_generate(user_input)

            # Check if the output indicates a filtered/invalid prompt or error
            if response['output']['text'].startswith("I'm sorry") or response['output']['text'].startswith("Error:"):
                print(f"\n🚫 System Message: {response['output']['text']}")
                continue

            # --- Display Final Results ---
            
            # Display the generated response
            print("\n🤖 Generated Response:")
            print(response['output']['text'])

            # Display the source citations
            citations = response.get('citations', [])
            if citations:
                print("\n📚 Citations (Sources Used):")
                for i, citation in enumerate(citations, 1):
                    # --- Defensive check to prevent 'list index out of range' error ---
                    retrieved_references = citation.get('retrievedReferences')
                    
                    if not retrieved_references or not isinstance(retrieved_references, list) or not retrieved_references[0]:
                        print(f"  [{i}] Source URI: Reference metadata missing for this citation.")
                        continue
                    
                    # Safely access the first retrieved reference
                    retrieved_ref = retrieved_references[0]
                    uri = retrieved_ref.get('uri', 'URI not found')
                    # ---------------------------------------------------
                    
                    # Clean up the URI for display
                    if uri.startswith("s3://"):
                         # Only show the file name and the full path for clarity
                         file_name = uri.split('/')[-1]
                         print(f"  [{i}] Source File: {file_name} (Path: {uri})")
                    else:
                        print(f"  [{i}] Source URI: {uri}")
            else:
                print("\n📚 No specific citations found for this answer.")

        except Exception as e:
            # This catch is now just for unexpected, top-level errors.
            print(f"\n🚨 An unexpected error occurred: {e}")
            break
            
if __name__ == "__main__":
    run_app()