"""compile_ucf.py: compile NTSC and PAL gci files for UCF.
Usage: python compile_ucf.py"""

import datetime
import subprocess

release_date = datetime.date.today().isoformat()

commands = ["python melee_gci_compiler.py -o ucf0.84b/ucf0.84bntsc_" + release_date + ".gci ucf0.84b/ucf0.84bntsc.mgc",
			"python melee_gci_compiler.py -o ucf0.84b/ucf0.84bntscfrozenstadium_" + release_date + ".gci ucf0.84b/ucf0.84bntscfrozenstadium.mgc",
			"python melee_gci_compiler.py --pal -o ucf0.84b/ucf0.84bpal_" + release_date + ".gci ucf0.84b/ucf0.84bpal.mgc",
			"python melee_gci_compiler.py --pal -o ucf0.84b/ucf0.84bpalfrozenstadium_" + release_date + ".gci ucf0.84b/ucf0.84bpalfrozenstadium.mgc"]

for command in commands:
	subprocess.run(command, shell=True, check=True)
