import requests

DRUPAL_API = "http://127.0.0.1:64533/jsonapi/node/faq"

def get_faqs():
    try:
        r = requests.get(DRUPAL_API)
        r.raise_for_status()
        data = r.json()
        faqs = [item['attributes']['body']['value'] for item in data['data']]
        return "\n".join(faqs)
    except Exception as e:
        print("Error fetching FAQs:", e)
        return ""

if __name__ == "__main__":
    print(get_faqs())
