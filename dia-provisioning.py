from diagrams import Cluster, Diagram
from diagrams.aws.devtools import CLI
from diagrams.generic import Generic
from diagrams.generic.os import LinuxGeneral
from diagrams.k8s import K8S
from diagrams.oci.devops import APIService
from diagrams.onprem.iac import Terraform
from diagrams.onprem.proxmox import ProxmoxVE, Pve

from dia_common import embed_images

with Diagram('diagram', filename='diagram', direction='TB', outformat='svg', show=False):
    with Cluster('Entwicklungsumgebung', graph_attr={'id': 'cluster_dev_env'}):
        with Cluster('Devbox', graph_attr={'id': 'cluster_devbox'}):
            cli_opentofu = CLI('opentofu', id='cli_opentofu')
            cli_kubectl = CLI('kubectl', id='cli_kubectl')
            cli_talosctl = CLI('talosctl', id='cli_talosctl')

    with Cluster('Supermicro X10DRH-iT', graph_attr={'id': 'cluster_supermicro_server'}):
        proxmoxve_node = ProxmoxVE('Proxmox', id='proxmoxve_node')
        with Cluster('VMs', graph_attr={'id': 'cluster_vms'}):
            with Cluster('Talos', graph_attr={'id': 'cluster_talos_nodes'}):
                with Cluster('411-talos-worker-2', graph_attr={'id': 'cluster_vm_talos_worker_2'}):
                    k8s_worker_2 = K8S('k8s', id='k8s_worker_2')
                    apiservice_worker_2 = APIService('Talos API', id='apiservice_worker_2')
                    linux_worker_2 = LinuxGeneral('Talos', id='linux_worker_2')

                with Cluster('410-talos-worker-1', graph_attr={'id': 'cluster_vm_talos_worker_1'}):
                    k8s_worker_1 = K8S('K8S_2', id='k8s_worker_1')
                    apiservice_worker_1 = APIService('Talos API', id='apiservice_worker_1')
                    linux_worker_1 = LinuxGeneral('Talos', id='linux_worker_1')

                with Cluster('400-talos-cp', graph_attr={'id': 'cluster_vm_talos_controlplane'}):
                    k8s_cp = K8S('K8S_3', id='k8s_cp')
                    apiservice_cp = APIService('Talos API', id='apiservice_cp')
                    linux_cp = LinuxGeneral('Talos', id='linux_cp')

    with Cluster('Terraform', graph_attr={'id': 'cluster_terraform_engine'}):
        terraform_opentofu = Terraform('OpenTofu', id='terraform_opentofu')
        with Cluster('Provider', graph_attr={'id': 'cluster_terraform_providers'}):
            provider_talos = Generic('siderolabs/talos', id='provider_talos')
            provider_proxmox = Pve('bpg/proxmox', id='provider_proxmox')

    provider_proxmox >> proxmoxve_node
    cli_talosctl >> apiservice_cp
    cli_talosctl >> apiservice_worker_1
    cli_kubectl >> k8s_cp
    cli_kubectl >> k8s_worker_1
    cli_kubectl >> k8s_worker_2
    cli_opentofu >> terraform_opentofu
    provider_talos >> apiservice_worker_2
    provider_talos >> apiservice_worker_1
    provider_talos >> apiservice_cp

embed_images('diagram.svg')
