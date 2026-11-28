# Dedicated local VM executor (infrastructure only)

Target: **bastion**, x86-64 Linux, existing Docker access, `/dev/kvm` (GID 992), four CPU shares, at least 14 GiB available memory and 30 GiB available disk. The VM receives 4 vCPUs / 12 GiB RAM / 28 GiB sparse disk; QEMU's container is capped at 4 CPUs / 14 GiB, no swap / 128 tasks. This is a dedicated VM on existing resources, not a paid service or privileged container. No host administrator change is required on the inspected machine.

Host AppArmor/seccomp remain active. The unprivileged QEMU container drops every capability, has a read-only root/no-new-privileges and only `/dev/kvm` device access plus its own disk directory. It has no Docker socket, repository, home or evaluation-data mount. The guest has its own kernel and default AppArmor, so its original outer author namespace and inner native Codex sandbox can both operate. Only SSH is forwarded, at host `127.0.0.1:22240`, authenticated by an ephemeral dedicated key with a pinned guest host key. Root SSH is coordinator-only; authors run as the separate non-sudo `researcher` user inside the original namespace.

Guest nftables permits the control SSH source, established replies, DNS/DHCP and outbound public IPv4 HTTPS. It rejects new private-network destinations. The inspected Docker bridge gateway is `172.29.0.1`; `configure_vm.py` names that exact source and `10.0.2.2` because captured packets proved Docker forwarding preserves the bridge source. On a different host, first inspect `docker network inspect bridge`; replace only that exact control source before generating the seed. Do not disable the firewall to recover control.

## Exact setup on a fresh state directory

Run as `juan` on bastion. These commands refuse to reuse generated keys/disks; retain prior failures. Existing state is `/home/juan/.local/share/pdac-v040-executor` and must **not** be reinitialized.

```sh
mkdir -p /home/juan/.local/share/pdac-v040-executor/{build,disks,receipts}
chmod 700 /home/juan/.local/share/pdac-v040-executor
cp docs/research/v0.4.0/evaluation/executor/Dockerfile /home/juan/.local/share/pdac-v040-executor/build/
docker build -t pdac-research-qemu:20261128 /home/juan/.local/share/pdac-v040-executor/build
curl -fLsS --max-time 180 https://cloud.debian.org/images/cloud/trixie/latest/debian-13-genericcloud-amd64.qcow2 -o /home/juan/.local/share/pdac-v040-executor/disks/base.qcow2
printf '%s  %s\n' 76488ba3bea2349cc595fedad7748b8ba98d6b36da398eaf2bbbae3db896ba1017d4ff41cd277926784cef2c1c11145a0d600f9b4afde9b8f174d698db0cda03 /home/juan/.local/share/pdac-v040-executor/disks/base.qcow2 | sha512sum -c -
python3 docs/research/v0.4.0/evaluation/executor/configure_vm.py
docker run --rm --network=none --read-only --cap-drop=ALL --security-opt=no-new-privileges:true --tmpfs /tmp:rw,nosuid,nodev,size=64m --user=1000:1000 --memory=512m --pids-limit=64 -v /home/juan/.local/share/pdac-v040-executor/disks:/vm:rw pdac-research-qemu:20261128 cloud-localds /vm/seed2.img /vm/user-data /vm/meta-data
docker run --rm --network=none --read-only --cap-drop=ALL --security-opt=no-new-privileges:true --user=1000:1000 --memory=512m --pids-limit=64 -v /home/juan/.local/share/pdac-v040-executor/disks:/vm:rw pdac-research-qemu:20261128 qemu-img create -f qcow2 -F qcow2 -b /vm/base.qcow2 /vm/research.qcow2 28G
python3 docs/research/v0.4.0/evaluation/executor/start_vm.py
```

The cloud image is Debian 13 `20261123-2671`, official HTTPS download checked against the recorded SHA512. `latest` may move: a mismatch stops setup; never update the pin silently. Its checksum was obtained over HTTPS; the cloud directory did not provide `SHA512SUMS.sign`, so this is **not** a verified OpenPGP image signature. Retain the verified base and built container image digest. The guest installs bubblewrap, git, Python, certificates, dbus user sessions, nftables and OpenSSH through Debian's signed package repositories. It enables `researcher`'s systemd user manager/linger; it does not disable guest security profiles or change namespace sysctls.

Copy the existing pinned Codex 0.172.0 package, verified Node 22.22.1 distribution and exact solver/ProductShape trees through the pinned SSH connection. Install Node under `/usr/local/lib/pdac-node` with `/usr/local/bin/node` pointing there: `/opt` is intentionally absent from the author namespace. Copy only public research source into `/srv/repos/product-definition-as-code/spec`. Transfer existing subscription authentication encrypted into the guest's restricted coordinator-owned source; never log it or put it into public archives. Per-session copies follow the original isolated transport. Private cases/oracle/answers stay on bastion and are never copied to the VM.

## Qualification and activation

As `researcher` in the guest, with `XDG_RUNTIME_DIR=/run/user/1000`:

```sh
cd /srv/repos/product-definition-as-code/spec
python3 docs/research/v0.4.0/evaluation/preflight.py /tmp/NEW-preflight
python3 docs/research/v0.4.0/evaluation/test_pilot.py
python3 docs/research/v0.4.0/evaluation/canary.py author /tmp/NEW-public-canary
```

Freeze the public canary outputs and copy them to the same host paths for independent deterministic `score.py` evaluation using only its public-cases/submission files. Return aggregate public outputs to the guest and run `canary.py review … --scored …` for a fresh documentary session. A pass requires artifacts, actual ProductShape apply, both author solvers, correct public deterministic outcomes and a separate completed review. Do not dispatch a trial on unit-test/preflight success alone. Original author/cohort/tool limits, private custody, metrics and thresholds are preserved. Freeze corrected source and the new manifest before the single authorized renewed trial.

## Rollback / containment

Stop only this executor: `docker stop --timeout 30 pdac-research-vm`. Keep its disk/receipts until artifacts and evidence are safely retained. Remove only its stopped container with `docker rm pdac-research-vm` when appropriate; do not use host-wide pruning. Remove subscription authentication from the guest after execution, before archiving a guest disk. Keys, seed images and disks are private operational state, excluded from GitHub. If the VM is lost before outputs freeze, preserve the failure and apply the authorized stop rule; do not silently restart authors. No host profile/sysctl/group change needs rollback because none was made.

Official operational references: [QEMU invocation](https://www.qemu.org/docs/master/system/invocation.html), [Debian cloud images](https://cloud.debian.org/images/cloud/trixie/), [Debian checksum/signature distinctions](https://www.debian.org/CD/verify). These describe mechanisms, not proof that this instance is qualified; recorded commands and the complete canary determine that.
