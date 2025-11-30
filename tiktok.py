import requests
import random
import time
import sys

class TikTokBooster:
    def __init__(self):
        self.session = requests.Session()
        self.stats = {'success': 0, 'fails': 0, 'views': 0, 'likes': 0, 'consecutive_fails': 0}
        
    def random_agent(self):
        agents = [
            'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mobile/15E148 Safari/604.1',
            'Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Mobile Safari/537.36'
        ]
        return random.choice(agents)
    
    def boost(self, url):
        try:
            headers = {
                'User-Agent': self.random_agent(),
                'Accept': 'application/json, */*',
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-Requested-With': 'XMLHttpRequest'
            }
            
            data = {
                'ns_action': 'freetool_start',
                'freetool[id]': '22',
                'freetool[token]': '',
                'freetool[process_item]': url,
                'freetool[quantity]': '100'
            }
            
            response = self.session.post(
                "https://boostgrams.com/action/",
                data=data,
                headers=headers,
                timeout=30
            )
            
            print(f"\n\033[90mResponse Status: {response.status_code}\033[0m")
            
            if response.status_code == 200:
                try:
                    json_response = response.json()
                    print(f"\033[90mJSON Response: {json_response}\033[0m")
                    
                    if json_response.get('statu') == True or json_response.get('statu') == 'true':
                        print(f"\033[92m✓ Session started successfully!\033[0m")
                        print(f"\033[90mToken: {json_response.get('freetool_process_token')}\033[0m")
                        print(f"\033[90mDelay: {json_response.get('freetool_delay_minute')} minutes\033[0m")
                        return True
                    else:
                        print(f"\033[91mAPI Error: {json_response}\033[0m")
                        return False
                except Exception as e:
                    print(f"\033[91mJSON Parse Error: {e}\033[0m")
                    print(f"\033[90mRaw Response: {response.text}\033[0m")
                    return False
            return False
            
        except Exception as e:
            print(f"\033[91mRequest Error: {e}\033[0m")
            return False
    
    def run(self):
        print("\n\033[96mTikTok Booster\033[0m")
        print("\033[90mEnter TikTok URL:\033[0m")
        url = input().strip()
        
        if not url:
            print("\033[91mNo URL provided\033[0m")
            return
            
        print(f"\n\033[92mTarget:\033[0m {url}")
        print("\033[93mStarting...\033[0m\n")
        
        while True:
            result = self.boost(url)
            
            if result:
                self.stats['success'] += 1
                self.stats['views'] += 100
                self.stats['likes'] += 100
                self.stats['consecutive_fails'] = 0
                
                print(f"\r\033[92m✓\033[0m Boost #{self.stats['success']} | "
                      f"\033[96m{self.stats['views']}\033[0m views | "
                      f"\033[95m{self.stats['likes']}\033[0m likes", end='')
                      
            else:
                self.stats['fails'] += 1
                self.stats['consecutive_fails'] += 1
                print(f"\r\033[91m✗\033[0m Failed | Attempt: {self.stats['fails']}", end='')
                
                if self.stats['consecutive_fails'] > 5:
                    print(f"\n\033[93mWaiting 5 seconds...\033[0m")
                    time.sleep(5)
                    self.stats['consecutive_fails'] = 0
            
            time.sleep(2)

if __name__ == "__main__":
    tool = TikTokBooster()
    
    try:
        tool.run()
    except KeyboardInterrupt:
        print(f"\n\n\033[93mResults:\033[0m")
        print(f"\033[92mSuccess: {tool.stats['success']}\033[0m")
        print(f"\033[96mViews: {tool.stats['views']}\033[0m")
        print(f"\033[95mLikes: {tool.stats['likes']}\033[0m")
    except Exception as e:
        print(f"\n\033[91mError: {e}\033[0m")
