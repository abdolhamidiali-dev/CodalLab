from database.analysis_result_repository import (
    AnalysisResultRepository,
)


def main():

    repository = AnalysisResultRepository()


    results = repository.get_all()


    print("=" * 50)
    print("ANALYSIS RESULTS DATABASE")
    print("=" * 50)


    for item in results:

        print(item)



if __name__ == "__main__":

    main()