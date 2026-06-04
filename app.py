from Flask import Flask, render_template, request, session
import random
app = Flask(__name__)
app.secret_key = 'abc123'
gioi_han = 10

@app.route('/', methods=['GET', 'POST'])
def index():
    # Khởi tạo game mới nếu chưa có
    if 'so_bi_mat' not in session:
        session['so_bi_mat'] = random.randint(1, 100)
        session['so_lan_doan'] = 0
        session['bang_xep_hang'] = []

    thong_bao = session.get('thong_bao', '')
    luot_con_lai = gioi_han - session['so_lan_doan']
    if request.method == 'POST':
        # Xử lý nút chơi lại
        if 'choi_lai' in request.form:
            session.clear()
            return render_template('index.html', thong_bao='', luot_con_lai=gioi_han, ket_thuc=False)
        
        # Xử lý đoán số
        doan_so = int(request.form['doan_so'])
        session['so_lan_doan'] += 1
        luot_con_lai = gioi_han - session['so_lan_doan']
        if doan_so < session['so_bi_mat']:
            thong_bao = "Số bạn đoán nhỏ hơn số bí mật."
        elif doan_so > session['so_bi_mat']:
            thong_bao = "Số bạn đoán lớn hơn số bí mật."
        else:
            thong_bao = f"Chúc mừng bạn đã đoán đúng số bí mật {session['so_bi_mat']} sau {session['so_lan_doan']} lần đoán!"
            session['bang_xep_hang'].append(session['so_lan_doan'])
            return render_template('index.html', thong_bao=thong_bao, luot_con_lai=luot_con_lai, ket_thuc=True) 
        if luot_con_lai == 0:
            thong_bao = f"Rất tiếc, bạn đã hết lần đoán. Số bí mật là {session['so_bi_mat']}."
            return render_template('index.html', thong_bao=thong_bao, luot_con_lai=luot_con_lai, ket_thuc=True) 
        session['thong_bao'] = thong_bao
    return render_template('index.html', thong_bao=thong_bao, luot_con_lai=luot_con_lai, ket_thuc=False)    
if __name__ == '__main__':    app.run(debug=True) 