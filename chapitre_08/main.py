import requests
from bs4 import BeautifulSoup
from pathlib import Path

def main():
    download_dir = Path("download")
    download_dir.mkdir(exist_ok=True)


    # url = 'http://localhost:8080'
    url = 'https://logs.eolem.com'
    response = requests.get(url,verify=False)
    soup = BeautifulSoup(response.text,"html.parser")

    print(soup.title)

    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log')]

    for a in all_a:
        url_file = f"{url}/{a}"
        response = requests.get(url_file,verify=False)
        
        dest = download_dir / str(a)
        
        with open(dest,'w') as f:
            f.write(response.text)
        





if __name__ == '__main__':
    main()