from pathlib import Path

def test_temporary_directory(tmp_path:Path):
    output_file=tmp_path/"test.txt"
    output_file.write_text("Ai class test",encoding="utf-8")

    assert output_file.exists()
    assert output_file.read_text(encoding="utf-8")=="Ai class test"