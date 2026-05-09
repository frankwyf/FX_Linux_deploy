# Currency Lens explanation
- deployement needs account first: https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/create-your-account
- exe file generate: https://blog.csdn.net/sinat_28916141/article/details/141452438
- installer command 1: pyinstaller --onefile --additional-hooks-dir=./hooks FX_Forecast.py --clean  
- modify the spec file (path, paramters)
- installer command 2: pyinstaller FX_Forecast.spec --clean

## Prophet Forecast
- yhat：预测的中位数值。
- yhat_lower：预测值的下限，通常是 95% 置信区间的下限。
- yhat_upper：预测值的上限，通常是 95% 置信区间的上限。