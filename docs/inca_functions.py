import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
from datetime import datetime, timezone, date
from io import StringIO

import pytz

import json


# df = pd.DataFrame(columns=['Number', 'City Name', 'Population'])
def countries(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    table = soup.find_all('table')
    df_country_list = pd.read_html(StringIO(str(table))) [0]
    return df_country_list

def countryPop(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    target = soup.find(
        "div", class_="col-md-8 country-pop-description").find_all_next("strong")[1]
    table = soup.find_all('table')
    df_country_hist = pd.read_html(StringIO(str(table)))[1]
    df_country_futu = pd.read_html(StringIO(str(table)))[2]
    df_all = pd.concat([df_country_hist, df_country_futu], ignore_index=True)
    df_all = df_all.sort_values(by=['Year'],ignore_index=True)
    df_all['Year'] = pd.to_datetime(df_all['Year'], format='%Y') 
    df_all.set_index('Year', inplace = True)
    #df_all['Population'] = df_all['Population'].astype(float).replace(',','')
    upsampled = df_all.resample('D')
    interpolated = upsampled.interpolate(method='linear')
    return interpolated


def cities(url, the_country):
    r = requests.get(url)
    soup = BeautifulSoup(r.content, 'html.parser')
    table = soup.find(
        #"td", class_="rpop prio1").find_all("")
        #"table", class_="table table-hover table-condensed table-list").find_all_next("5px") , "style": " font-size:17px; text-align:left; padding-left:10px; padding-top:5px; padding-bottom:5px"
        "table", class_="table table-hover table-condensed table-list")
    #row = table.tbody.find_all('tr')
    xx = 0
    #population = row[3].text.strip()
    
    cities_df = pd.DataFrame()
    

    for row in table.tbody.find_all('tr'):
        columns = row.find_all('td')
        temp = pd.DataFrame(
            {
                "Row": [row],
                "Name": [columns[1].text.strip()],
            }
        )
        cities_df = pd.concat([cities_df, temp])
    
    cities_df = cities_df.sort_values(by='Name', ascending = True)
    return cities_df, table
 
def city(url, the_country, the_city, table):

    for row in table.tbody.find_all('tr'):    
        # Find all data for each column
        columns = row.find_all('td')
    
        if(columns != []):
            number = columns[0].text.strip()
            city_name = columns[1].text.strip()
            population = columns[2].text.strip()
            if (city_name == the_city):
                print('Current population in '+the_city+', '+the_country+' is ' + population+ ' inhabitants.')
                xx = 1
                pop = population
        
    if (xx == 0):
        print('Sorry, your location is not in the database!')
        pop = 0
    return pop
    


# print('Please type a country name')
# the_country_big = input()

# print('You selected, ' + the_country_big+', thank you!')
# the_country = the_country_big.lower()

# cities_df, city_table = cities("https://www.worldometers.info/world-population/"+the_country+"-population/", the_country)
# print(cities_df['Name'])
    
# print('Please type a city name from the list')
# the_city = input()
# print('You selected, ' + the_city+', thank you!')

# city_pop = city("https://www.worldometers.info/world-population/"+the_country+"-population/", the_country, the_city, city_table)
# pop_df = countryPop("https://www.worldometers.info/world-population/"+the_country+"-population/")

# lati = 59.5291
# longi = 10.83945
# tz_ = "Europe/Berlin"


# now = datetime.now(pytz.timezone(tz_))
# url = f"https://archive-api.open-meteo.com/v1/archive?latitude="+str(lati)+"&longitude="+str(longi)+"&start_date=2021-08-31&end_date="+now.strftime("%Y-%m-%d")+"&daily=temperature_2m_mean,precipitation_sum&timezone=auto"
# url_f = f"https://api.open-meteo.com/v1/forecast?latitude="+str(lati)+"&longitude="+str(longi)+"&hourly=temperature_2m,precipitation,rain&timezone=auto"
# response = requests.get(url)
# response_f = requests.get(url_f)
# res = response.json()
# res_f = response_f.json()

# forecast_df = pd.DataFrame.from_records(res_f['hourly'])
# forecast_df['time']= pd.to_datetime(forecast_df['time'])
# forecast_df = forecast_df.set_index('time')
# forecast_df_d = forecast_df.resample('D').mean()
# forecast_df_d = forecast_df_d.drop(columns='rain')
# forecast_df_d = forecast_df_d.rename(columns={'precipitation':'precipitation_sum','temperature_2m':'temperature_2m_mean'})

# wea_df = pd.DataFrame.from_records(res['daily'])
# wea_df['time']= pd.to_datetime(wea_df['time'])
# wea_df = wea_df.set_index('time')
# wea_df = wea_df[:-1]
# wea_df = wea_df.ffill()
# wea_df = wea_df._append(forecast_df_d)

# duration = len(wea_df)

# current_year = date.today().year
# pop_country_this_year = pop_df.loc[str(current_year)+'-01-01']['Population']
# pop_ratio = float(city_pop.replace(',','')) / pop_country_this_year

# wea_df['Pop'] = pop_df['Population'] * pop_ratio

# waste_all_df = pd.read_excel('./waste_data.xlsx', sheet_name = 'Country Statistics')
# waste_all_df = waste_all_df.set_index('Country')

# waste_df = pd.DataFrame
# waste_df = pd.DataFrame(pd.date_range('2015-01-01','2060-12-31',freq = 'D'),columns=['time'])
# waste_df = waste_df.set_index('time')

# waste_df['GDP'] = np.nan
# waste_df['MSW'] = np.nan
# waste_df['perc_plastic'] = np.nan
# waste_df['Mismanagement'] = np.nan

# waste_df.loc['2015-01-01','GDP'] = waste_all_df['2015 Per Capita GDP (2016 USD)'][the_country_big]
# waste_df.loc['2020-01-01','GDP'] = waste_all_df['2020 Per Capita GDP (2016 USD)'][the_country_big]
# waste_df.loc['2040-01-01','GDP'] = waste_all_df['2040 Per Capita GDP (2016 USD)'][the_country_big]
# waste_df.loc['2060-01-01','GDP'] = waste_all_df['2060 Per Capita GDP (2016 USD)'][the_country_big]

# waste_df['GDP'] = waste_df['GDP'].interpolate(method='linear')
# gdp_msw_factor = waste_all_df['2015 median Per Capita MSW (kg.y-1)'][the_country_big] / (waste_all_df['2015 Per Capita GDP (2016 USD)'][the_country_big]**(0.3433))
# waste_df['MSW'] = gdp_msw_factor * waste_df['GDP']**0.3433
# waste_df['Mismanagement'] = waste_all_df['2015 median Mismanaged MSW fraction (%)'][the_country_big] - (0.00313 * (waste_df['GDP']-waste_all_df['2015 Per Capita GDP (2016 USD)'][the_country_big]))
# waste_df['Mismanagement'] = np.where(waste_df['Mismanagement']<=1 , 1, waste_df['Mismanagement'])

# waste_df.loc['2015-01-01','MSW'] = waste_all_df['2015 median Per Capita MSW (kg.y-1)'][the_country_big]
# waste_df.loc['2015-01-01','perc_plastic'] = waste_all_df['2015 median MSW Plastic Ratio (%)'][the_country_big]
# waste_df.loc['2015-01-01','Mismanagement'] = waste_all_df['2015 median Mismanaged MSW fraction (%)'][the_country_big]

# waste_df.loc['2060-01-01','perc_plastic'] = waste_all_df['2015 median MSW Plastic Ratio (%)'][the_country_big] * (1.005)**45
# waste_df['perc_plastic'] = waste_df['perc_plastic'].interpolate(method='linear')

# wea_df['MSW'] = waste_df['MSW']
# wea_df['p_plastic'] = waste_df['perc_plastic']
# wea_df['Misman'] = waste_df['Mismanagement']

# print(wea_df.head())
# print(wea_df.tail())
