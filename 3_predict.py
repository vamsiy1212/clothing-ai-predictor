import joblib

model = joblib.load('ai_model.pkl')

def predict_price(item, size, brand):
    item_code = {'T-Shirt':0, 'Dress':1, 'Jeans':2, 'Shirt':3, 'Jacket':4}[item]
    size_code = {'S':0, 'M':1, 'L':2}[size]
    price = model.predict([[item_code, size_code, brand]])[0]
    return f"${price:.0f}"

# YOUR AI IN ACTION!
print("🤖 AI PRICE PREDICTIONS:")
print(predict_price('Dress', 'S', 9))   # ~$65
print(predict_price('Jeans', 'L', 7))   # ~$45
print(predict_price('T-Shirt', 'M', 8)) # ~$25
