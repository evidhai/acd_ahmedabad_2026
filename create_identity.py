import sys
from bedrock_agentcore.services.identity import IdentityClient

def setup():
    import boto3
    region = boto3.Session().region_name or "us-west-2"
    client = IdentityClient(region)
    provider_name = "hello-ai-identity"
    api_key_value = "your-very-secret-api-key-here"
    
    print(f"Creating API key credential provider: {provider_name}")
    try:
        response = client.create_api_key_credential_provider({
            "name": provider_name,
            "apiKey": api_key_value
        })
        print(f"Created: {response}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    setup()

