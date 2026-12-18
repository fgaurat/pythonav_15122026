import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time
import threading
import concurrent.futures
import asyncio
import httpx
import warnings
warnings.filterwarnings('ignore')

async def download_and_save(url,a,download_dir):
    url_file = f"{url}/{a}"
    response = requests.get(url_file,verify=False)
    
    dest = download_dir / str(a)
    
    with open(dest,'w') as f:
        f.write(response.text)


async def async_requests_download_and_save(url,log_file,download_dir):
    url_log_file = f"{url}/{log_file}"
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, requests.get, url_log_file)
    
    dest = download_dir / log_file
    with open(dest,'w') as f:
        f.write(response.text)

        
async def httpx_download_and_save(url,a,download_dir,client):
    url_file = f"{url}/{a}"
    response = await client.get(url_file)
    
    dest = download_dir / str(a)
    
    with open(dest,'w') as f:
        f.write(response.text)




async def main():

    start = time.perf_counter()
    # download_dir = Path("chapitre_08") / "download"
    download_dir = Path("download")
    download_dir.mkdir(exist_ok=True)

    # url = 'http://localhost:8080'
    url = 'https://logs.eolem.com'
    response = requests.get(url,verify=False)
    soup = BeautifulSoup(response.text,"html.parser")

    print(soup.title)

    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log')]

    coroutines = []
    async with httpx.AsyncClient(verify=False) as client:
        for a in all_a:
            coroutines.append(httpx_download_and_save(url,a,download_dir,client))

        await asyncio.gather(*coroutines)

    end = time.perf_counter()

    print(f"{end-start:.3f} s") 


if __name__ == '__main__':
    asyncio.run(main())
    