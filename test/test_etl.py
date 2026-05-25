from scripts.etl_pipeline import run_etl


def test_run_etl():

    result = run_etl()

    assert result is True
 