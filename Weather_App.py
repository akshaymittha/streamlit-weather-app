import streamlit as st
import requests as rq

st.set_page_config(page_title='Weather App', layout='wide')
st.title('🌥️ Live Weather App')

api_key = '3a59912bbbf347c99d9170222260204'
base_url = 'https://api.weatherapi.com/v1/current.json'

st.sidebar.header('⚙️ Settings')
temp_unit = st.sidebar.selectbox(label='Temperature Unit', options=('Celsius', 'Fahrenheit'))
days = st.sidebar.slider('Forecast Days', min_value=1, max_value=7, value=3)
show_humidity = st.sidebar.checkbox('Humidity', value=True)
show_wind_speed = st.sidebar.checkbox('Wind Speed', value=True)

city = st.text_input(label='Enter city name')

if st.button('Get Weather') and city:
    url = f'{base_url}/forecast.json?key={api_key}&q={city}&days={days}&aqi=no'
    req = rq.get(url)

    if req.status_code == 200:
        data = req.json()

        city = data['location']['name']
        country = data['location']['country']
        icon = 'https:' + data['current']['condition']['icon']
        temp = data['current']['temp_c']
        text = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_speed = data['current']['wind_kph']

        if temp_unit == 'Celsius':
            temp = data['current']['temp_c']
        else:
            temp = data['current']['temp_f']

        st.subheader(f'{city}, {country}')
        st.image(icon, width=80)

        col1, col2 = st.columns(2)

        with col1:
            st.write(f'🌡️Temperature: {temp} {temp_unit[0]}')
        with col2:
            st.write(f'⛅Condition: {text}')

        if show_humidity:
            st.write(f'Humidity: {humidity}%')
        if show_wind_speed:
            st.write(f'Wind Speed: {wind_speed}km/h')

        st.markdown('------------------')

        st.header(f'🗓️ {days} - Days Forecast')

        forecast_day = data['forecast']['forecastday']

        for day in forecast_day:
            date = day['date']
            if temp_unit == 'Celsius':
                min_temp = day['day']['mintemp_c']
                max_temp = day['day']['maxtemp_c']
            else:
                min_temp = day['day']['mintemp_f']
                max_temp = day['day']['maxtemp_f']

            condition = day['day']['condition']['text']
            icon_url = 'https:' + day['day']['condition']['icon']

            col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

            with col1:
                st.write(f'🗓️ {date}')
            with col2:
                st.image(icon, width=50)
            with col3:
                st.write(f'🔻 Min: {min_temp} {temp_unit[0]}')
            with col4:
                st.write(f'🔺 Max: {max_temp} {temp_unit[0]}')
            st.write(f'⛅ {condition}')

            st.markdown('------------------')

    else:
        st.error('City not found')

