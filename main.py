import os
import requests
from datetime import datetime
from zoneinfo import ZoneInfo


def get_json(url, params):
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def main():
    location = {'latitude': 25.033, 'longitude': 121.5654, 'timezone': 'Asia/Taipei'}
    weather = get_json('https://api.open-meteo.com/v1/forecast', {
        **location, 'daily': 'temperature_2m_max,precipitation_probability_max', 'forecast_days': 1})['daily']
    air = get_json('https://air-quality-api.open-meteo.com/v1/air-quality', {
        **location, 'current': 'us_aqi'})['current']
    temperature = weather['temperature_2m_max'][0]
    rain = weather['precipitation_probability_max'][0]
    aqi = air['us_aqi']
    if any(v is None for v in (temperature, rain, aqi)):
        raise ValueError('API 資料不完整')
    advice = []
    if rain >= 60:
        advice.append('☔ 請攜帶雨傘')
    if temperature >= 33:
        advice.append('☀️ 注意防曬與補充水分')
    if aqi >= 100:
        advice.append('😷 建議配戴口罩')
    if not advice:
        advice.append('✅ 適合外出通勤')
    today = datetime.now(ZoneInfo('Asia/Taipei')).strftime('%Y-%m-%d')
    message = '\n'.join([f'🚇 智慧通勤通知｜台北市 {today}', f'最高溫度：{temperature}°C', f'最高降雨機率：{rain}%', f'目前美國 AQI：{aqi}', '通勤建議：', *advice])
    token = os.environ.get('TELEGRAM_BOT_TOKEN')
    chat_id = os.environ.get('TELEGRAM_CHAT_ID')
    if not token or not chat_id:
        raise ValueError('缺少 Telegram 環境變數')
    try:
        response = requests.post(f'https://api.telegram.org/bot{token}/sendMessage', json={'chat_id': chat_id, 'text': message}, timeout=30)
        if not response.ok or not response.json().get('ok'):
            raise RuntimeError(f'Telegram 傳送失敗，HTTP {response.status_code}')
    except requests.RequestException:
        raise RuntimeError('Telegram 網路連線失敗') from None
    print('通知傳送成功')


if __name__ == '__main__':
    main()
