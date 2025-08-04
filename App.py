from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
history = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tinh", methods=["POST"])
def tinh():
    data = request.json
    try:
        tien_dat = float(data.get("tien_dat", 0))
        tong_cuoc = float(data.get("tong_cuoc", 0))
        hu = float(data.get("hu", 0))
        if tong_cuoc == 0:
            return jsonify(error="Tổng cược không được bằng 0!")
        result = (tien_dat * hu) / tong_cuoc
        history.append({
            "tien_dat": tien_dat,
            "tong_cuoc": tong_cuoc,
            "hu": hu,
            "result": result
        })
        return jsonify(result=result, history=history[-10:])
    except:
        return jsonify(error="Dữ liệu không hợp lệ!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
