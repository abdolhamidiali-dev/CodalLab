import pandas as pd

from services.report_dispatcher import ReportDispatcher


dispatcher = ReportDispatcher()

df = pd.DataFrame()


print("Testing invalid report type:")

try:

    dispatcher.dispatch(
        "unknown",
        df,
    )

except ValueError as e:

    print("PASS")
    print(e)


print()

print("Testing monthly dispatch:")

try:

    result = dispatcher.dispatch(
        "monthly",
        df,
    )

    print("PASS")
    print(type(result))

except Exception as e:

    print("FAILED")
    print(type(e).__name__)
    print(e)
