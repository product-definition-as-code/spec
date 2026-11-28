import json,os,subprocess
from pathlib import Path
root=Path(os.environ.get('PDAC_VM_STATE','/home/juan/.local/share/pdac-v040-executor'));keys=root/'keys';keys.mkdir(mode=0o700)
for name in ('control','guest-host'):
 subprocess.run(['ssh-keygen','-q','-t','ed25519','-N','','-C','pdac-dedicated-vm','-f',str(keys/name)],check=True)
pub=(keys/'control.pub').read_text().strip()
user={'name':'researcher','uid':1000,'shell':'/bin/bash','lock_passwd':True,'ssh_authorized_keys':[pub]}
config={'hostname':'pdac-research-vm','manage_etc_hosts':True,'users':[user,{'name':'root','lock_passwd':True,'ssh_authorized_keys':[pub]}],'disable_root':False,'ssh_pwauth':False,'ssh_keys':{'ed25519_private':(keys/'guest-host').read_text(),'ed25519_public':(keys/'guest-host.pub').read_text().strip()},'package_update':True,'package_upgrade':False,'packages':['bubblewrap','git','python3','ca-certificates','dbus-user-session','nftables','openssh-server'],'write_files':[{'path':'/etc/ssh/sshd_config.d/10-pdac.conf','content':'PasswordAuthentication no\nKbdInteractiveAuthentication no\nPermitRootLogin prohibit-password\nAllowUsers root researcher\nAllowAgentForwarding no\nAllowTcpForwarding no\nX11Forwarding no\n'},{'path':'/etc/nftables.conf','content':'''#!/usr/sbin/nft -f
flush ruleset
table inet pdac {
 chain input { type filter hook input priority 0; policy drop;
  iifname "lo" accept
  ct state established,related accept
  tcp dport 22 ip saddr { 10.0.2.2, 172.29.0.1 } accept
  udp dport 68 accept
 }
 chain output { type filter hook output priority 0; policy drop;
  oifname "lo" accept
  ct state established,related accept
  ip daddr 10.0.2.3 udp dport 53 accept
  ip daddr 10.0.2.3 tcp dport 53 accept
  udp sport 68 udp dport 67 accept
  ip daddr { 0.0.0.0/8, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.168.0.0/16, 224.0.0.0/4, 240.0.0.0/4 } reject
  meta nfproto ipv4 tcp dport 443 accept
 }
 chain forward { type filter hook forward priority 0; policy drop; }
}
'''}],'runcmd':[['loginctl','enable-linger','researcher'],['mkdir','-p','/srv/repos/product-definition-as-code'],['chown','researcher:researcher','/srv/repos/product-definition-as-code'],['systemctl','restart','ssh'],['systemctl','enable','--now','nftables'],['touch','/var/lib/pdac-bootstrap-complete']]}
(root/'disks/user-data').write_text('#cloud-config\n'+json.dumps(config,indent=2)+'\n');(root/'disks/meta-data').write_text('instance-id: pdac-research-20261128\nlocal-hostname: pdac-research-vm\n')
(root/'known_hosts').write_text('[127.0.0.1]:22240 '+(keys/'guest-host.pub').read_text())
for p in (root/'disks/user-data',root/'disks/meta-data',root/'known_hosts'):p.chmod(0o600)
