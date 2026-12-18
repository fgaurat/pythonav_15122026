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

async def download(queue_download:asyncio.Queue,queue_save:asyncio.Queue):
    while True:
        url,a,download_dir,client = await queue_download.get()
        url_file = f"{url}/{a}"
        response = await client.get(url_file)
        message = a,download_dir,response.text
        queue_save.put_nowait(message)
        queue_download.task_done()

async def save(queue_save:asyncio.Queue):
    while True:
        a,download_dir,content = await queue_save.get()
        dest = download_dir / str(a)
        with open(dest,'w') as f:
            f.write(content)
        queue_save.task_done()


async def main():
    start = time.perf_counter()
    
    queue_download = asyncio.Queue()
    queue_save = asyncio.Queue()
    
    nb_download_workers = 10
    nb_save_workers = 10

    tasks = []

    for i in range(nb_download_workers):
        t = asyncio.create_task(download(queue_download,queue_save))
        tasks.append(t)
        

    for i in range(nb_save_workers):
        t = asyncio.create_task(save(queue_save))
        tasks.append(t)
    
    download_dir = Path("download")
    download_dir.mkdir(exist_ok=True)

    # url = 'http://localhost:8080'
    url = 'https://logs.eolem.com'
    response = requests.get(url,verify=False)
    soup = BeautifulSoup(response.text,"html.parser")

    print(soup.title)

    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log')]

    async with httpx.AsyncClient(verify=False) as client:
        for a in all_a:
            message = url,a,download_dir,client
            queue_download.put_nowait(message)
        
        await queue_download.join()
        await queue_save.join()

    [t.cancel() for t in tasks]
    
    end = time.perf_counter()
    print(f"{end-start:.3f} s") 


if __name__ == '__main__':
    asyncio.run(main())