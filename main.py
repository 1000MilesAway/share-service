from flask import Flask, render_template, abort
from utils.db import get_link_by_id
import json

app = Flask(__name__)



@app.route('/share/<link_id>')
def show_link(link_id):
    """Страница с ссылкой по ID"""
    data = get_link_by_id(link_id)
    
    
    urls = json.loads(data['urls'])
    img = json.loads(data['img']) 
    if urls is None:
        abort(404, description=f"Ссылка с ID {link_id} не найдена")
    
    return render_template('links.html', link=urls, img=img)

@app.errorhandler(404)
def not_found(error):
    """Обработка ошибки 404"""
    return render_template('error.html', error=error), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)