import re
import requests
import chainlit as cl

def search_products(keyword: str) -> str:
    try:
        url = "https://hackathon-apis.vercel.app/api/products"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        products = response.json()

        # Extract price condition—supporting both under and above
        price_limit = None
        price_above = False
        text = keyword.lower()

        above_match = re.search(r"(?:above|over|greater than)\s*\$?(\d+)", text)
        under_match = re.search(r"(?:under|below)\s*\$?(\d+)", text)

        if above_match:
            price_limit = int(above_match.group(1))
            price_above = True
        elif under_match:
            price_limit = int(under_match.group(1))
            price_above = False

        # Extract keywords excluding stopwords & digits
        words = re.findall(r"\b\w+\b", text)
        stopwords = {
            "the", "with", "under", "above", "for", "of", "and", "or", "a", "an",
            "in", "to", "below", "between", "is", "best", "good", "reviews",
            "want", "buy", "i", "need", "show", "like", "price", "than", "greater", "less", "over"
        }
        keywords = [w for w in words if w not in stopwords and not w.isdigit()]

        filtered = []
        for p in products:
            name = p.get("name", "").lower()
            price = p.get("price", None)
            category = p.get("category", {}).get("name", "").lower()

            if price is None or not name:
                continue

            searchable_text = f"{name} {category}"
            matches_all = all(re.search(rf"\b{re.escape(kw)}\b", searchable_text) for kw in keywords)
            if not matches_all:
                continue

            # Apply price filter logic
            if price_limit is not None:
                if price_above:
                    if price <= price_limit:
                        continue
                else:
                    if price > price_limit:
                        continue

            filtered.append(f"- {p['name']} | ${price}")

        return "\n".join(filtered[:5]) if filtered else "No matching products found."

    except Exception as e:
        return f"API ERROR: {str(e)}"

@cl.on_chat_start
async def on_start():
    await cl.Message(content="👋 Welcome to the Shopping Agent! What products are you looking for?").send()

@cl.on_message
async def on_message(message: cl.Message):
    results = search_products(message.content)
    await cl.Message(content=f"🔍 Matching Products:\n{results}").send()

# import re
# import requests
# import chainlit as cl

# def search_products(keyword: str) -> str:
#     try:
#         url = "https://hackathon-apis.vercel.app/api/products"
#         response = requests.get(url, timeout=5)
#         response.raise_for_status()
#         products = response.json()

#         # Extract price condition
#         price_limit = None
#         price_match = re.search(r"(?:under|below)\s*\$?(\d+)", keyword.lower())
#         if price_match:
#             price_limit = int(price_match.group(1))

#         # Clean and filter keywords
#         words = re.findall(r'\b\w+\b', keyword.lower())
#         stopwords = {
#             "the", "with", "under", "above", "for", "of", "and", "or", "a", "an",
#             "in", "to", "below", "between", "is", "best", "good", "reviews",
#             "want", "buy", "i", "need", "show", "like"
#         }
#         keywords = [w for w in words if w not in stopwords and not w.isdigit()]

#         filtered = []
#         for p in products:
#             name = p.get("name", "").lower()
#             price = p.get("price", None)
#             category = p.get("category", {}).get("name", "").lower()

#             if not name or price is None:
#                 continue

#             # Combine searchable fields
#             searchable_text = f"{name} {category}"

#             # Match only if ALL keywords are present as words (not substrings)
#             matches_all = all(re.search(rf'\b{re.escape(kw)}\b', searchable_text) for kw in keywords)

#             if matches_all:
#                 if price_limit is None or price <= price_limit:
#                     filtered.append(f"- {p['name']} | ${price}")


#         return "\n".join(filtered[:5]) if filtered else "No matching products found."

#     except Exception as e:
#         return f"API ERROR: {str(e)}"

# # ✅ Use async and await in Chainlit handlers

# @cl.on_chat_start
# async def on_start():
#     await cl.Message(content="👋 Welcome to the Shopping Agent! What products are you looking for?").send()

# @cl.on_message
# async def on_message(message: cl.Message):
#     results = search_products(message.content)
#     await cl.Message(content=f"🔍 Matching Products:\n name: {results} Category: {search_products.category}").send()

# import terminal
# import os
# import re
# from agents import Agent,Runner
# from terminal import config
# import requests

# def search_products(keyword :str  ) -> str:
#     try:
#         url = "https://hackathon-apis.vercel.app/api/products"
#         response = requests.get(url)
#         response.raise_for_status()  # Raise an error for bad responses
#         products = response.json()
#         print("API Response:", products)
#         words = re.findall(r'\b\w+\b', keyword.lower())
#         stopwords = {"the", "with", "under", "above","for", "of", "and", "or", "a", "an", "in", "to", "below", "between","is","best"}
#         keywords = [w for w in words if w not in stopwords]

#         filtered = []
#         for p in products:
#             title = p.get("title", "").lower()
#             price = p.get("price", None)
#             if not title or price is None:
#                 continue
#             if any(kw in title for kw in keywords):
#                 filtered.append(f"- {p['title']} | $ {price}")
#                     # "description": p.get("description", ""),
#                     # "image": p.get("image", "")
                
#         if filtered:
#             return "\n".join(filtered[:5])
#         else:
#             return ""
#     except Exception as e:
#         return f"API ERROR: {str(e)}"
    
# def main():
#     print("Welcome to the Shopping Agent")
   

#     # user_input =input("what products are you looking for?")

#     # agent = Agent(
#     #     name = "Shopping Agent",
#     #     instructions ="You are a helpful shopping assistant that answers product related questions",
#     # )

#     # result = Runner.run_sync(agent,user_input,run_config = config)
#     # result = result.final_output

#     # product_results = search_products(user_input)

#     # if product_results:
#     #     print("\n Matching Products:\n", product_results)
#     # print("\n Agent Answer :\n",result)
    

# if __name__ == "__main__":
#     main()
