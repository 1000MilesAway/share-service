from flask import Flask, render_template, abort, request, jsonify
from utils.db import get_link_by_id
import json
import requests

from utils.settings import API_URL
app = Flask(__name__)

@app.route('/')
def main_page():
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

@app.route('/search')
def create_page():
    """Страница для отправки ссылки в API"""
    return render_template('search.html')


@app.route('/api/create_link', methods=['POST'])
def api_create_link():
    """Proxy endpoint: accepts URL or text query, calls external API, returns multilink"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Missing request body"}), 400

        # Determine which field is provided
        if 'url' in data:
            payload = {"url": data["url"]}
            endpoint = f"{API_URL}/search/front"
        elif 'query' in data:
            payload = {"url": data["query"]}
            endpoint = f"{API_URL}/search/front/query"
        else:
            return jsonify({"error": "Missing 'url' or 'query'"}), 400

        # Call external API
        resp = requests.post(endpoint, json=payload, timeout=10)

        if resp.status_code != 200:
            return jsonify({
                "error": f"External API returned {resp.status_code}",
                "details": resp.text
            }), 502

        api_data = resp.json()

        multilink = api_data.get("multilink")
        if not multilink:
            return jsonify({"error": "API did not return 'multilink'"}), 500

        # Return result
        return jsonify({
            "multilink": multilink,
            "title": api_data.get("title"),
            "image": api_data.get("media_data", {}).get("image")
        })

    except requests.exceptions.Timeout:
        return jsonify({"error": "External API timeout"}), 504

    except requests.exceptions.RequestException as e:
        return jsonify({
            "error": "External API request failed",
            "details": str(e)
        }), 500

    except Exception as e:
        return jsonify({
            "error": "Unexpected error",
            "details": str(e)
        }), 500



@app.errorhandler(404)
def not_found(error):
    """Обработка ошибки 404"""
    return render_template('error.html', error=error), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)