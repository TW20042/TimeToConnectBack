import sys 
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from repositories.procesing.adapter.postegreAdapter import postgreAdapter
from repositories.utils.benchmark import Benchmark

Teams = postgreAdapter('teams')
Teams.connect()
time100, average100 = Benchmark(Teams.getAll, 100, 100).getExecutionTime()
time1000, average1000 = Benchmark(Teams.getAll, 1000, 100).getExecutionTime()
time10000, average10000 = Benchmark(Teams.getColumn, 10000, 100).getExecutionTime()
Teams.disconnect()

print(f'average:  {average10000 * 100:4f}    ms', '\n' 
      f'max:      {max(time10000) * 100:4f}  ms', '\n'
      f'min:      {min(time10000) * 100:4f}  ms')

