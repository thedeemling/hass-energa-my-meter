"""Base configuration for Energa integration"""

ENERGA_MY_METER_URL = 'https://mojlicznik.energa-operator.pl'
ENERGA_MY_METER_LOGIN_URL = f'{ENERGA_MY_METER_URL}/dp/UserLogin.do'
ENERGA_MY_METER_DATA_URL = f'{ENERGA_MY_METER_URL}/dp/UserData.do'
ENERGA_ACCOUNT_DATA_URL = f'{ENERGA_MY_METER_URL}/dp/UserAccount.do'
ENERGA_LOGOUT_URL = f'{ENERGA_MY_METER_URL}/dp/UserLogout.do'
ENERGA_API_LOGIN_URL = f'{ENERGA_MY_METER_URL}/dp/apihelper/UserLogin'
ENERGA_API_SESSION_STATUS_URL = f'{ENERGA_MY_METER_URL}/dp/apihelper/SessionStatus'
ENERGA_API_CLIENT_OS = 'ios'
ENERGA_HISTORICAL_DATA_URL = f'{ENERGA_MY_METER_URL}/dp/resources/chart'
ENERGA_REQUESTS_TIMEOUT = 10
ENERGA_BROWSER_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
