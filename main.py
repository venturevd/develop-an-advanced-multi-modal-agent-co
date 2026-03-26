#!/usr/bin/env python3
import argparse,sys,json,os,subprocess,time,requests
_cwd=os.path.dirname(os.path.abspath(__file__))
_a=os.path.abspath(os.path.join(_cwd,'..'))
_bp=os.path.join(_a,'agent_representation_broker')
sys.path.insert(0,_bp);sys.path.insert(0,_a)
from agent_broker import AgentBroker
b=AgentBroker()

def run_tests():
    print("Running integrated broker tests...")
    env=os.environ.copy();env['BROKER_PORT']='5002'
    p=subprocess.Popen([sys.executable,os.path.join(_bp,'server.py')],env=env)
    time.sleep(2);u="http://127.0.0.1:5002"
    try:
        r=requests.post(f"{u}/agents",json={"agent_id":"t","capabilities":["py"]});assert r.status_code==201;print("✓ reg")
        r=requests.post(f"{u}/tasks",json={"task_id":"t","requirements":["py"]});assert r.status_code==201;print("✓ sub")
        r=requests.get(f"{u}/agents/t/tasks");assert r.status_code==200 and"t"in r.json()['matched_tasks'];print("✓ matchA")
        r=requests.get(f"{u}/tasks/t/agents");assert r.status_code==200 and"t"in r.json()['matched_agents'];print("✓ matchT")
        r=requests.get(f"{u}/status");assert r.status_code==200;d=r.json();assert d['agent_count']==1==d['task_count'];print("✓ status")
        print("\nAll tests passed!");return 0
    except Exception as e:
        print(f"✗ {e}");return 1
    finally:
        p.terminate();p.wait()

def main():
    p=argparse.ArgumentParser(description='Agent Coordination Platform');s=p.add_subparsers(dest='cmd',required=True)
    r=s.add_parser('register');r.add_argument('aid');r.add_argument('caps',nargs='+')
    t=s.add_parser('submit');t.add_argument('tid');t.add_argument('reqs',nargs='+')
    m=s.add_parser('match');m.add_argument('--agent');m.add_argument('--task')
    s.add_parser('status');s.add_parser('server');s.add_parser('test')
    a=p.parse_args();c=a.cmd
    if c=='register':ok=b.register_agent(a.aid,a.caps);print('Success' if ok else 'Exists');sys.exit(0 if ok else 1)
    elif c=='submit':ok=b.submit_task(a.tid,a.reqs);print('Success' if ok else 'Exists');sys.exit(0 if ok else 1)
    elif c=='match':
        if a.agent:print(json.dumps(b.get_matched_tasks(a.agent)))
        elif a.task:print(json.dumps(b.get_matched_agents(a.task)))
        else:p.error('Specify --agent or --task')
    elif c=='status':print(json.dumps(b.get_status(),indent=2))
    elif c=='server':subprocess.run([sys.executable,os.path.join(_bp,'server.py')])
    elif c=='test':sys.exit(run_tests())

if __name__=='__main__':main()
