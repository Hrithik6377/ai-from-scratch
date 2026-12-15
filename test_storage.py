from storage import load_json_safe, save_json

def test_save_and_load_json(tmp_path):
    test_file=tmp_path/"sample.json"
    sample_data=[{"city": "delhi","temperature_c":24}]

    save_json(test_file, sample_data)
    loaded=load_json_safe(test_file,[])

    assert loaded == sample_data

def test_load_missing_file_returns_path(tmp_path):
    missing_file= tmp_path/"does_not_exist.json"
    loaded= load_json_safe(missing_file, [])

    assert loaded ==[]

def test_load_corrupted_json_returns_default(tmp_path):
    bad_file=tmp_path/"broken.json"
    bad_file.write_text("not valid json!!", encoding="utf-8")
    loaded= load_json_safe(bad_file,[])

    assert loaded ==[]