from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import EventType

class ActionGreetWithName(Action):
    def name(self) -> Text:
        return "action_greet_with_name"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        user_name = (tracker.get_slot("name") or "").strip()
        if user_name:
            dispatcher.utter_message(text=f"Hello {user_name}! How can I help you today?")
        else:
            dispatcher.utter_message(response="utter_ask_name")
        return []
a
class ActionSubmitBooking(Action):
    def name(self) -> Text:
        return "action_submit_booking"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[EventType]:
        room_type = tracker.get_slot("room_type") or "standard"
        guests = tracker.get_slot("guests") or "1"
        checkin = tracker.get_slot("checkin_date") or "TBD"
        checkout = tracker.get_slot("checkout_date") or "TBD"

        # Here you could call your PMS/booking API. For now, just confirm:
        dispatcher.utter_message(
            text=(
                f"Great! I've noted a {room_type} room for {guests} guest(s), "
                f"check-in {checkin}, check-out {checkout}. Shall I confirm the reservation?"
            )
        )
        return []
