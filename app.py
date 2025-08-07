from flask import Flask, jsonify

app = Flask(__name__)

# بيانات المنتجات المؤقتة
products = [
    {"id": 1, "name": "هاتف ذكي", "price": 2000, "stock": 10},
    {"id": 2, "name": "حاسوب محمول", "price": 3500, "stock": 5},
    {"id": 3, "name": "سماعات", "price": 500, "stock": 20}
]

@app.route('/api/products', methods=['GET'])
def get_products():
    return jsonify(products)

@app.route('/api/cart', methods=['POST'])
def add_to_cart():
    # سيتم تنفيذ هذه الوظيفة لاحقاً
    return jsonify({"message": "تمت إضافة المنتج إلى السلة"})

if __name__ == '__main__':
    app.run(debug=True)