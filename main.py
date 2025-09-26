from flask import Flask, render_template, abort
from utils.db import get_link_by_id
import json

app = Flask(__name__)

@app.route('/')
def main_page(link_id):
    """Страница с ссылкой по ID"""
    return render_template('index.html')

@app.route('/share/<link_id>')
def show_link(link_id):
    """Страница с ссылкой по ID"""
    try:
        data = get_link_by_id(link_id)
    except ValueError as e:
        return render_template('error.html')
    
    urls = json.loads(data['urls'])
    title = data['title']
    img = data['img']
    if urls is None:
        abort(404, description=f"Ссылка с ID {link_id} не найдена")
    
    urls_to_template = {}
    for k, v in urls.items():
        if v:
            urls_to_template[k] = v["url"]
    
    return render_template('links.html', link=urls_to_template, img=img, title=title)

@app.errorhandler(404)
def not_found(error):
    """Обработка ошибки 404"""
    return render_template('error.html', error=error), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)