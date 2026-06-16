import requests
from bs4 import BeautifulSoup

# Pass your live browser session cookies to bypass the login
cookies = {
    "csrftoken": "redacted",
    "__cf_bm": "redacted",
    "sessionid": "redacted"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
}

user_numbers = {}

# returns username of url or -1 if errored/private , will also return -1 of your own profile even if you are public since if you are logged in it does not display the username
def getUsername(target_url) :
    response = requests.get(target_url, headers=headers, cookies=cookies)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Target the unique class 'username' inside the <span> tag
        username_element = soup.find("span", class_="username")
        
        
        if username_element:
            username = username_element.text.strip()
            # for testing / debug
            # print(f"Target Username Found: {username}")
            return(username)
        else:
            # print("Could not find the username class on this page context.")
            return(-1)
    else:
        # print(f"Connection Failed. Status code: {response.status_code}")
        return(-1)


for i in range(1,500):
    target_url = "https://pprx.gg/scorebrowser/scores/" + str(i)
    res = getUsername(target_url);
    if(res != -1):
        user_numbers[res] = i

#generate markdown file
md = '''
## Usernames and Public Profile in PPRX
| Username | URL | 
| --- | --- |

'''
for usr,num in user_numbers.items():
    md = md + "| " + usr + " |" + "| " + "https://pprx.gg/scorebrowser/scores/" + str(num) + " |" + "\n"

with open("README.md", "w", encoding="utf-8") as file:
    file.write(md)


