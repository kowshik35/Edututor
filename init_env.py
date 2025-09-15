# Milestone 2: Environment Initialization
import os
from dotenv import load_dotenv
load_dotenv()
def check_env():
    keys = ['IBM_API_KEY','IBM_URL','PINECONE_API_KEY','GOOGLE_API_KEY']
    for k in keys:
        print(f"{k}: {'SET' if os.getenv(k) else 'MISSING'}")
if __name__ == '__main__':
    check_env()
