import requests


try : 
    res = requests.get("https://nilesh-g.github.io/learn-web/data/novels.json")
    res.raise_for_status
    result = res.json()
    print("result type:", type(result))
    for item in result:
        print(item)

    print(result)

except Exception as e : 
    print(f"ERROR : {e}")
    