from agents.autozone_ai_agent import analyseAutozoneParts
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv)
    asyncio.run(analyseAutozoneParts(prompt))