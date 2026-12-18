# SwiggySquad user guide

- [Download the illustrated user manual (PDF)](../assets/SwiggySquad-User-Manual.pdf)
- [Download the presentation quick guide (PPTX)](../assets/SwiggySquad-Quick-Guide.pptx)
- [Browse the screen previews](../SS/)

SwiggySquad lets a group choose food together while each person tracks their own items and budget. Payment buttons in this prototype only simulate payment. Keep **Demo mode** on for demos; it prevents the app from placing an order.

SwiggySquad lets a group choose food together while each person tracks their own items and budget. Payment buttons in this prototype only simulate payment. Keep **Demo mode** on for demos; it prevents the app from placing an order.

## 1. Start a squad

1. Open SwiggySquad and enter your name and a per-person budget.
2. Choose a saved Swiggy delivery address, or press **Use my current location**.
3. If using current location, allow the browser's location prompt. Check the detected address and enter the Swiggy account holder's 10-digit mobile number. This is required by Swiggy when saving a new address. The app sends the coordinates to OpenStreetMap's Nominatim reverse-geocoding service to identify the street address, then saves the address to the connected Swiggy account when you create the squad.
4. Press **Create a squad**. Copy the invite link and send it to friends.

Location is requested only after you press the location button. If the browser denies access, enable location permission in browser settings and retry. If address lookup is incomplete, fill in the editable full address, street, city, and postal-code fields. In mock mode the GPS coordinates can still be used for the demo; live Swiggy requires the complete address fields and account phone. You can always choose a saved/sample address instead. Mock mode creates a demo-only location; it does not save an address to Swiggy.

For a live Swiggy address, connect the Swiggy account first. Swiggy's `create_address` tool requires a complete address, city, postal code, account name, and 10-digit account phone. The current-location flow supplies the location and asks you for the phone; if the service cannot identify a complete address, choose one of your saved Swiggy addresses instead. [Swiggy create_address reference](https://mcp.swiggy.com/builders/docs/reference/food/create_address/).

## 2. Invite friends and pick food

1. Friends open the invite link in their own browser tab and enter a name.
2. Search for a restaurant or use one of the quick cuisine buttons.
3. Choose a restaurant. Each friend can add their own menu items to the shared cart.
4. Check the per-person budget bar. Press **AI pick** to get a suggestion that fits the remaining budget.
5. The squad and cart refresh across browser tabs every two seconds.

## 3. Split the bill

1. Press **Build Swiggy cart** to create the shared cart and show the bill.
2. Review item totals, shared fees, and delivery-threshold progress.
3. Each person presses **Pay my share**. Payment is simulated; no money is collected.
4. With `DRY_RUN=true` (the default), **Place order** stays locked and no order is sent to Swiggy.

## Connect Swiggy for live data

Set `MOCK_MODE=false`, configure the OAuth callback as described in the main README, and press **Connect Swiggy**. Complete Swiggy authorization before creating a squad with a new current-location address. If the Swiggy sign-in page says that the OAuth client is not whitelisted, request client access through Swiggy Builders Club; use mock mode for the walkthrough while access is pending. Use **Swiggy MCP activity** to inspect sanitized tool calls and responses.

## Location permission tips

- Browser geolocation requires permission and a secure context. `http://localhost` is allowed for local development; deployed sites should use HTTPS.
- If location permission is blocked, enable it for the site in browser settings and try again, or select a saved Swiggy address.
- The address lookup needs a street and postal address result. Indoor GPS can be imprecise, so check the detected address before creating the squad.
- You can avoid a new location lookup by selecting an existing saved address from the delivery-address list.
