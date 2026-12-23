# Phase 15 real-data B = 12 / 16 cells on Azure (budget: $20)

Runs the eight B = 12 / 16 cells on the seeded 30-dataset subsample frozen in `results/phase15/config.json`.

One spot VM, about 18 compute hours. At about $0.85/h for `Standard_E64s_v5` spot (East US), that is roughly
$16 for compute plus under $1 for disk and IP.

## 1. Create the VM (portal)

- Image: Ubuntu Server 24.04 LTS; size: `Standard_E64s_v5` (64 vCPU, 512 GiB).
- Azure Spot: on; eviction type "capacity only" with max price $0.90/h; eviction policy: Deallocate.
- OS disk: 64 GiB Standard SSD; SSH key authentication.
- Management > Auto-shutdown: on, about 20 hours after creation. This deallocates the VM, which stops compute
  billing even if the run script fails to stop it.
- Cost Management > Budgets: a $20 budget on the resource group, with an alert at 80%.
- New subscriptions may need a quota increase for 64 "Standard ESv5 Family" vCPUs (Quotas page).

## 2. Copy and start

```bash
scp phase15_bundle.tgz azureuser@<VM-IP>:~
ssh azureuser@<VM-IP>
tar xzf phase15_bundle.tgz && cd bundle && nohup bash run_azure.sh 18 > run_azure.out 2>&1 &
```

Progress: `tail -f ~/bundle/rbdp/docs/paper4_continuation/rbdp/results/phase15/azure.log`.

## 3. Collect and clean up

The script packs `~/phase15_azure_results.tgz` and shuts the OS down when the 18 hours are used or every cell is
done. Copy the results back before deleting anything:

```bash
scp azureuser@<VM-IP>:~/phase15_azure_results.tgz .
```

An OS shutdown leaves the VM "Stopped" but still allocated, so deallocate it (or delete the resource group) in the
portal afterwards. The cells run in this order: (T, B) = (64, 12), (128, 12), (64, 16), (32, 12), (128, 16),
(256, 12), (32, 16), (256, 16); whatever is not reached is reported as not run. Unpack the results into `data/azure/` (not into the results folder); `azure_scaling.jsonl` is then copied to `results/phase15/`, where analyze.py reads it.
