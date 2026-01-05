import requests
import argparse
from time import sleep

parser = argparse.ArgumentParser()
parser.add_argument('--url', help='Target URL', required=True)
parser.add_argument('--wordlist', help='Directory Wordlist', required=True)

args = parser.parse_args()

def directory_buster(url, wordlist):
    print('[/] Testing directories')
    sleep(2)
    print('[/] All available directories will be printed out with a [+] sign')
    try:
        with open(wordlist, 'r') as f:
            if url[-1] == '/':
                url = url[:-1]
            for w in f:
                dir = w.strip()
                if dir:
                    attempt = f'{url}/{dir}'
                    try:
                        response = requests.get(attempt)
                        if response.status_code in [200, 204, 301, 302, 307, 401, 403]:
                            print(f'[+] {attempt}')
                    except requests.exceptions.ConnectionError as e:
                        print(f'[!] Error with {attempt}: {e}')
                
    except FileNotFoundError:
        print('[!] Wordlist file not found')
    except KeyboardInterrupt:
        print('\n[!] Process finished by user')

if __name__ == '__main__':
    directory_buster(args.url, args.wordlist)

