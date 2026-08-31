"""Run the unmodified skill gates with an explicit isolated contract path.

Only the --contracts-root argument changes, never acceptance rules or commands.
Requires an exclusive desktop lease and process PYTHONPATH to psyflow-task137.
"""
import importlib.util
import os
from pathlib import Path
import sys
workspace=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('skill_gates',workspace/'skills/task-build/scripts/run_gates.py')
gates=importlib.util.module_from_spec(spec);spec.loader.exec_module(gates)
original=gates._validate_command
def validate_command(*args):
    command=original(*args)
    index=command.index('--contracts-root')+1
    command[index]=os.environ.get('TAPS_CONTRACTS_ROOT',str(workspace/'taps/contracts'))
    return command
gates._validate_command=validate_command
if __name__=='__main__':sys.exit(gates.main())
