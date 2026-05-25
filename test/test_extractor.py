import pytest

from scripts.extractor import Extractor


def test_extract_invalid_file():

    extractor = Extractor()

    with pytest.raises(FileNotFoundError):

        extractor.extract_csv("wrong_file.csv")
 