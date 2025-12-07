SHELL:=/bin/zsh

all: 1 2 3

1:
	gcc sum.c -o sum && hyperfine -N "./sum $$((2_000_000_000))" >> results.txt
	hyperfine -N "uv run loop.py 100_000_000" >> results.txt

2:
	hyperfine -N "uv run dict.py 20_000_000" >> results.txt
	hyperfine -N "uv run parse_http_request.py 40_000" >> results.txt

3:
	hyperfine -N "uv run download_webpage.py 10" >> results.txt
	hyperfine -N "./run_python.sh 100" >> results.txt

4:
	hyperfine -N "uv run write_to_disk.py 1_000_000_000" >> results.txt
	hyperfine -N "uv run write_to_memory.py 2_000_000_000" >> results.txt

5:
	hyperfine -N "./grep_bytes.sh $$((2_000_000_000))" >> results.txt
	hyperfine -N "./find_filenames.sh $$((500_000))" >> results.txt

generate: message.json message.msgpack indexed_db.sqlite unindexed_db.sqlite

message.json:
	uv run generate.py

message.msgpack:
	uv run generate.py

indexed_db.sqlite:
	uv run generate.py

unindexed_db.sqlite:
	uv run generate.py

6: generate
	hyperfine -N "uv run json_parse.py 2_000" >> results.txt
	hyperfine -N "uv run msgpack_parse.py 4_000" >> results.txt

7: generate
	hyperfine -N "uv run database_indexed.py 60_000" >> results.txt
	hyperfine -N "uv run database_unindexed.py 1" >> results.txt

8:
	hyperfine -N "uv run hash.py $$((500_000_000))" >> results.txt
	hyperfine -N "uv run bcrypt_hash.py $$((3))" >> results.txt

9:
	gcc -O2 fill_array.c -o fill_array && hyperfine -N "./fill_array $$((500_000_000))" >> results.txt
	gcc -O2 fill_array_out_of_order.c -o fill_array_out_of_order && hyperfine -N "./fill_array_out_of_order $$((50_000_000))" >> results.txt