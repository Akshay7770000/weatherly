from PyQt5.QtWidgets import QApplication, QMainWindow, QGraphicsOpacityEffect,QCompleter,QButtonGroup
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation
from weatherly import Ui_MainWindow
from dotenv import load_dotenv
import os
import sys
import requests
import datetime


load_dotenv()
api_key = os.getenv("OWM_API_KEY")


class main(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.stackedWidget.setCurrentIndex(0)

        # loadingscreen fade in and out
        self.fade_in(self.ui.stackedWidget.widget(0))

        self.progress_value = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        self.timer.start(20)

        # suggestion of city names
        cities = ["London", "Paris", "New York", "Tokyo", "Delhi", "Trivandrum", "Sydney"]
        cities = ["Trivandrum","Kochi","Kollam","Kozhikode","Alappuzha","Kannur","Palakkad","Thrissur","Kottayam","Malappuram","london","paris","New york","Tokyo","Delhi","Karnataka"]


        completer = QCompleter(cities, self.ui.lineEdit_city)
        completer.setCaseSensitivity(False)         
        completer.setFilterMode(Qt.MatchContains)    
        self.ui.lineEdit_city.setCompleter(completer)


        # -----------
        self.ui.pushButton_getWeather.clicked.connect(self.getweatherbtn)


        self.ui.pushButton_navCurrentWeather_2.clicked.connect(self.backtosearch)

        self.group = QButtonGroup(self)
        self.group.addButton(self.ui.pushButton_celsius)
        self.group.addButton(self.ui.pushButton_fahrenheit)
        self.group.setExclusive(True) 

        self.ui.pushButton_celsius.clicked.connect(self.celsiusclick)
        self.ui.pushButton_fahrenheit.clicked.connect(self.fahrenheitclicked)


        # btn
        self.ui.pushButton_celsius.setChecked(True)



    def fade_in(self, widget, duration=1000):
        self.effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(self.effect)
        self.anim_in = QPropertyAnimation(self.effect, b"opacity")
        self.anim_in.setDuration(duration)
        self.anim_in.setStartValue(0)
        self.anim_in.setEndValue(1)
        self.anim_in.start()
    def fade_out(self, widget, duration=1000, finished_callback=None):
        effect = widget.graphicsEffect()
        if not effect:
            effect = QGraphicsOpacityEffect(widget)
            widget.setGraphicsEffect(effect)
        self.anim_out = QPropertyAnimation(effect, b"opacity")
        self.anim_out.setDuration(duration)
        self.anim_out.setStartValue(1)
        self.anim_out.setEndValue(0)
        if finished_callback:
            self.anim_out.finished.connect(finished_callback)
        self.anim_out.start()
    def update_progress(self):
        self.progress_value += 1
        self.ui.progressBar_loading.setValue(self.progress_value)
        if self.progress_value >= 100:
            self.timer.stop()
            # Fade out page 0, then switch to page 1
            self.fade_out(self.ui.stackedWidget.widget(0),duration=1000,finished_callback=lambda: self.ui.stackedWidget.setCurrentIndex(1))



    def getweatherbtn(self):
        temp=self.ui.lineEdit_city.text()
        self.url=f"https://api.openweathermap.org/data/2.5/weather?q={temp}&appid={api_key}&units=metric"
        try:

            response = requests.get(self.url)
            if response.status_code == 200:
                self.ui.stackedWidget.setCurrentIndex(2)
                
                data = response.json()

                self.temperatureinc=data["main"]["temp"]
                self.description=data["weather"][0]["main"]


                self.ui.label_bigTemp.setText(str(data["main"]["temp"])+" °C")

                self.ui.label_5.setText(data["name"])
                self.ui.label_6.setText(data["sys"]["country"])

                now = datetime.datetime.now()
                current_info = now.strftime("%Y-%m-%d | %H:%M:%S | %A")

                self.ui.label_dateTime.setText(current_info)

                self.ui.label_condition.setText(data["weather"][0]["description"])

                self.ui.label_feelsLike.setText("Feels like " + str(data["main"]['feels_like']))
                self.ui.label_humidityValue.setText(str(data["main"]['humidity'])+" %")
                self.ui.label_windValue.setText(str(data["wind"]['speed'])+" m/s")
                self.ui.label_visibilityValue.setText(str(data["visibility"]/1000)+" km")
                self.ui.label_pressureValue.setText(str(data["main"]['pressure'])+" hPa")


                # sunrise and sunset time 
                tz = datetime.timezone(datetime.timedelta(seconds=data["timezone"]))

                local_sunrise = datetime.datetime.fromtimestamp(data["sys"]["sunrise"], tz)
                local_sunset  = datetime.datetime.fromtimestamp(data["sys"]["sunset"], tz)
                sunrise_str = local_sunrise.strftime("%I:%M %p")  
                sunset_str  = local_sunset.strftime("%I:%M %p")

                self.ui.label_sunriseValue.setText(sunrise_str) 
                self.ui.label_sunsetValue.setText(sunset_str) 


                self.ui.label_tempMaxValue.setText(str(data["main"]["temp_max"])+" °C")
                self.ui.label_tempMinValue.setText(str(data["main"]["temp_min"])+" °C")
                self.ui.label_tempFeelsValue.setText(str(data["main"]["feels_like"])+" °C")\
                
                self.ui.label_windSpeedValue.setText(str(data["wind"]["speed"])+" m/s")
                self.ui.label_windGustValue.setText(str(data["wind"]["gust"])+" m/s")

                self.ui.label_8.setText(str(data["clouds"]["all"]))


                # last overview
                self.ui.label_overviewWeatherValue.setText(data["weather"][0]["description"])
                self.ui.label_overviewIdValue.setText(str(data["weather"][0]["id"]))
                self.ui.label_overviewCountryValue.setText(data["sys"]["country"])
                self.ui.label_overviewCoordsValue.setText(data["sys"]["country"])

                lat = data["coord"]["lat"]
                lon = data["coord"]["lon"]
                lat_dir = "N" if lat >= 0 else "S"
                lon_dir = "E" if lon >= 0 else "W"
                coords_str = f"{abs(lat):.4f}{lat_dir}, {abs(lon):.4f}{lon_dir}"
                self.ui.label_overviewCoordsValue.setText(coords_str)

                current_time = now.strftime("%I:%M %p")

                self.ui.label_overviewLocalTimeValue.setText(str(current_time))

                current_time_with_tz = now.strftime("%I:%M %p %Z")
                self.ui.label_overviewTimezoneValue.setText(current_time_with_tz)

                #about the weather
                self.ui.label_aboutText.setText("It's "+data["weather"][0]["description"]+" with "+str(data["main"]["temp"]))
                self.imageselection()


            elif response.status_code==404:
                self.ui.errordisplabel.setText("Enter valid City Name")

            else:
                self.ui.errordisplabel.setText("Error occured")



        except requests.exceptions.ConnectionError:
            self.ui.errordisplabel.setText("No Internet Connection")
        except requests.exceptions.Timeout:
            self.ui.errordisplabel.setText("The request timed out")
        except :
            self.ui.errordisplabel.setText("Unexpected error") 
       

    def backtosearch(self):
        self.ui.stackedWidget.setCurrentIndex(1)

    def celsiusclick(self):
        self.ui.label_bigTemp.setText(str(self.temperatureinc)+" °C")
    def fahrenheitclicked(self):
        temp=(self.temperatureinc * 9/5) + 32
        self.ui.label_bigTemp.setText(str(temp)+" °F")   


    def imageselection(self):
        print("working")
        if self.description == "Thunderstorm":
            info = "thunderstorm_img.png"
        elif self.description == "Drizzle":
            info = "drizzle.png"
        elif self.description == "Rain":
            self.ui.label_dateTime.setStyleSheet("color: black;")
            info = "rain.png"
        elif self.description == "Snow":
            info = "snow.png"
        elif self.description == "Clear":
            info = "clear_weatherimg1.png"
        elif self.description == "Clouds":
            info = "clouds.png"
        else:
            info = "atmosphere.png"

        self.ui.horizontalWidget_3.setObjectName("horizontalWidget_3")

        self.ui.horizontalWidget_3.setStyleSheet(f"""
            #horizontalWidget_3 {{
                border-image: url(:/images/{info}) 0 0 0 0 stretch stretch;
            }}
        """)
        
app = QApplication(sys.argv)

window = main()
window.show()

sys.exit(app.exec_())