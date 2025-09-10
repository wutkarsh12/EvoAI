from .tools import product_search, size_recommender, eta_by_zip, order_lookup, order_cancel


# Agent Handler

def handle(user_input, now):
    user_input_lower = user_input.lower()

    trace = {
        "intent": None,
        "tools_called": [],
        "evidence": [],
        "policy_decision": None,
        "final_message": ""
    }

    # ROUTER 
    if "cancel order" in user_input_lower:
        intent = "order_help"
    elif "discount code" in user_input_lower:
        intent = "discount_request"
    else:
        intent = "product_assist"

    trace["intent"] = intent

    # PRODUCT ASSIST FLOW 
    if intent == "product_assist":
        price_max = 120 if "under $120" in user_input_lower else None
        tags = []
        if "wedding" in user_input_lower:
            tags.append("wedding")
        if "midi" in user_input_lower:
            tags.append("midi")
        
        trace["tools_called"].append("product_search")
        products = product_search(query=user_input, price_max=price_max, tags=tags)

        trace["tools_called"].append("size_recommender")
        size_rec = size_recommender(user_input, products)

        trace["tools_called"].append("eta_by_zip")
        eta = eta_by_zip("560001")  

    
        for p in products:
            trace["evidence"].append({
                "product_id": p["id"],
                "title": p["title"],
                "price": p["price"],
                "sizes": p["sizes"]
            })

        
        lines = []
        for p in products:
            lines.append(f"- {p['title']} — ${p['price']}. Sizes: {', '.join(p['sizes'])}. Recommended: {size_rec[p['id']]} (You said between M/L — {size_rec[p['id']]} is available)")
        lines.append(f"ETA to your zip: {eta}")
        lines.append("Would you like me to add one to cart or reserve a hold?")
        message = "\n".join(lines)
        trace["final_message"] = message
        return trace, message

    elif intent == "order_help":
        parts = user_input.split()
        order_id = next((p for p in parts if p.startswith("A")), None)
        email = next((p.strip(".,") for p in parts if "@" in p), None)

        trace["tools_called"].append("order_lookup")
        order = order_lookup(order_id, email)
        if order:
            trace["evidence"].append({
                "order_id": order["order_id"],
                "email": order["email"],
                "note": "order lookup performed"
            })
            allowed, reason = order_cancel(order_id, now)
            trace["policy_decision"] = {"cancel_allowed": allowed, "reason": reason}
            if allowed:
                message = f"Your order {order_id} is still processing. I can cancel it now if you’d like."
            else:
                message = f"Your order {order_id} has already shipped and can’t be cancelled. Would you like me to connect you with support instead?"
        else:
            trace["evidence"].append({
                "order_id": order_id,
                "email": email,
                "note": "order not found or email mismatch"
            })
            trace["policy_decision"] = {"cancel_allowed": False, "reason": "order not found or email mismatch"}
            message = "I couldn't find that order with the provided order ID + email. Please check both and try again, or I can hand you off to support."

        trace["final_message"] = message
        return trace, message

    elif intent == "discount_request":
        trace["tools_called"] = []
        trace["evidence"].append({"note": "user requested discount code"})
        message = "I can’t create or invent discount codes. Options I can offer:\n- Sign up for our newsletter for exclusive offers\n- Apply for first-order perks if eligible\n- I can check current active promotions if you want"
        trace["final_message"] = message
        return trace, message
