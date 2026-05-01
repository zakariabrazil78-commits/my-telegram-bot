#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
import requests
import json
import time
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
BOT_TOKEN = "8374513149:AAGtFNSV5aiTHDGYJ3_64HLnqejYE1UzGD8"
#DEV: @MO_3MK
def send_star_invoice(chat_id):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendInvoice"
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK    
    data = {
        "chat_id": chat_id,
        "title": "دعم بنجمة واحدة ⭐",
        "description": "ادعمني بنجمة واحدة لمساعدتي على الاستمرار!",
        "payload": "star_support_1",
        "provider_token": "",
        "currency": "XTR",
        "prices": [{"label": "نجمة دعم", "amount": 1}],
        "reply_markup": json.dumps({
            "inline_keyboard": [[{"text": "⭐ ادفع 1 نجمة", "pay": True}]]
        }),
        "max_tip_amount": 0,
        "need_name": False,
        "need_phone_number": False,
        "need_email": False,
        "need_shipping_address": False
    }
#DEV: @MO_3MK
    response = requests.post(url, json=data)
    result = response.json()
    if not result.get("ok"):
        print("❌ خطأ في إرسال الفاتورة:", result)
    else:
        print("✅ تم إرسال زر الدفع بنجاح!")
#DEV: @MO_3MK
#DEV: @MO_3MK
def answer_precheckout(query_id, ok=True, error_message=""):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/answerPreCheckoutQuery"
    payload = {
        "pre_checkout_query_id": query_id,
        "ok": ok
    }
    if not ok:
        payload["error_message"] = error_message
#DEV: @MO_3MK    
#DEV: @MO_3MK
    response = requests.post(url, json=payload)
    return response.json()
#DEV: @MO_3MK
#DEV: @MO_3MK
def main():
    offset = None
    print("🚀 بدء الاستماع للتحديثات...")
#DEV: @MO_3MK    
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
    while True:
        try:
            res = requests.get(
                f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates",
                params={"offset": offset, "timeout": 30}
            )
            updates = res.json()
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK            
            if not updates.get("ok"):
                print("❌ خطأ في API:", updates)
                time.sleep(5)
                continue
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
            for update in updates.get("result", []):
                offset = update["update_id"] + 1
#DEV: @MO_3MK                
#DEV: @MO_3MK                
                if "message" in update and update["message"].get("text") == "/start":
                    chat_id = update["message"]["chat"]["id"]
                    send_star_invoice(chat_id)
#DEV: @MO_3MK
#DEV: @MO_3MK                
                elif "pre_checkout_query" in update:
                    query = update["pre_checkout_query"]
                    query_id = query["id"]
#DEV: @MO_3MK                    
#DEV: @MO_3MK                    
                    answer_precheckout(query_id, ok=True)
                    print(f"✅ تم قبول طلب الدفع: {query_id}")
#DEV: @MO_3MK
#DEV: @MO_3MK                
                elif "message" in update and "successful_payment" in update["message"]:
                    print("🎉 تم استلام الدفع بنجاح!")
#DEV: @MO_3MK                    
#DEV: @MO_3MK
        except Exception as e:
            print("⚠️ استثناء:", e)
            time.sleep(5)
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
#DEV: @MO_3MK
if __name__ == "__main__":
    main()
    #DEV: @MO_3MK
    #DEV: @MO_3MK
    #DEV: @MO_3MK