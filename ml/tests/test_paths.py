from bushfire_alert.paths import PROCESSED_DATA, RAW_DATA


def test_data_folders_exist():
    assert RAW_DATA.is_dir()
    assert PROCESSED_DATA.is_dir()
