import requests,threading
def a():
	a = requests.get(f'''https://api.telegram.org/bot9195426546:AAHUS5ny_Hdk4SIrFY2WBgNW1SthSaFzFAY/sendMessage?chat_id=7234859265&text=.''')

threads = []
for i in range(100):
    thread = threading.Thread(target=a)
    thread.daemon = True
    thread.start()
    threads.append(thread)
for thread in threads:
    thread.join()
