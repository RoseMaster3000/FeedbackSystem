rem see py versions [py --list]
py -3.12 -m venv virt
"virt/Scripts/activate.bat"
python.exe -m pip install --upgrade pip
pip install -r requirements.txt