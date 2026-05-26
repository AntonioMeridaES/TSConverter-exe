# -*- coding: utf-8 -*-
import urllib.request, json
req = urllib.request.Request('https://api.github.com/repos/AntonioMeridaES/EKConverter/actions/runs')
res = urllib.request.urlopen(req)
data = json.loads(res.read())
for r in data['workflow_runs'][:5]:
    print(f"{r['name']} - {r['status']} - {r['conclusion']}")

