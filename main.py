from flask import Flask, render_template, abort
from utils.db import get_link_by_id
import json

app = Flask(__name__)

def get_icon(service_name):
    """Возвращает иконку Font Awesome для сервиса"""
    icons = {
        'youtube': 'youtube',
        'spotify': 'spotify',
        'apple': 'apple',
        'apple-music': 'music',
        'vk': 'vk',
        'vkontakte': 'vk',
        'yandex': 'yandex',
        'yandex-music': 'music',
        'soundcloud': 'soundcloud',
        'deezer': 'play-circle',
        'google': 'google',
        'google-play': 'play'
    }
    return icons.get(service_name.lower(), 'external-link-alt')


@app.route('/')
def index():
    """Главная страница"""
    return '''
    <h1>Главная страница</h1>
    <p>Доступные ссылки:</p>
    <ul>
        <li><a href="/links/1">Ссылка 1</a></li>
        <li><a href="/links/2">Ссылка 2</a></li>
        <li><a href="/links/3">Ссылка 3</a></li>
    </ul>
    '''

@app.route('/share/<link_id>')
def show_link(link_id):
    """Страница с ссылкой по ID"""
    data = get_link_by_id(link_id)
    
    urls = json.loads(data['urls'])
    
    if urls is None:
        abort(404, description=f"Ссылка с ID {link_id} не найдена")
    
    return render_template('links.html', link=urls)

@app.errorhandler(404)
def not_found(error):
    """Обработка ошибки 404"""
    return render_template('error.html', error=error), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)