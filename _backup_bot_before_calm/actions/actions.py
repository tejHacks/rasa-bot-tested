from typing import Any, Dict, List, Text
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

LOCAL_FAQ = {
    "breakfast": "Breakfast is served from 7:00 to 10:30.",
    "parking": "Yes, we have free on-site parking for guests.",
    "pool": "The pool is open from 08:00 to 22:00.",
    "wifi": "Yes, free high-speed Wi-Fi is available throughout the hotel.",
    "pets": "We allow small pets under 10 kg with a small cleaning fee.",
    "shuttle": "We provide an airport shuttle upon request for a fee."
}

def find_faq_answer(user_text: str) -> str:
    t = user_text.lower()
    if "breakfast" in t or "завтрак" in t:
        return LOCAL_FAQ["breakfast"]
    if "parking" in t or "парков" in t:
        return LOCAL_FAQ["parking"]
    if "pool" in t or "бассейн" in t:
        return LOCAL_FAQ["pool"]
    if "wi-fi" in t or "wifi" in t or "вайфай" in t:
        return LOCAL_FAQ["wifi"]
    if "pet" in t or "животн" in t:
        return LOCAL_FAQ["pets"]
    if "shuttle" in t or "трансфер" in t:
        return LOCAL_FAQ["shuttle"]
    return ""

class ActionAnswerFaq(Action):
    def name(self) -> Text:
        return "action_answer_faq"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        last_msg = (tracker.latest_message or {}).get("text") or ""
        ans = find_faq_answer(last_msg)
        if ans:
            dispatcher.utter_message(text=ans)
        else:
            # This exact text triggers your OpenAI fallback in server.js
            dispatcher.utter_message(text="I'm not sure how to answer that.")
        return []
