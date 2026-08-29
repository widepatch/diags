from diagrams import Cluster, Diagram, Edge
from diagrams.generic.network import Switch
from diagrams.k8s.controlplane import APIServer, CM, KubeProxy, Kubelet, Scheduler
from diagrams.onprem.compute import Server
from diagrams.onprem.dns import Coredns
from diagrams.onprem.network import Internet
from diagrams.onprem.proxmox import ProxmoxVE

from dia_common import embed_images

with Diagram('proxmox_talos_k8s_network', filename='proxmox_talos_k8s_network', direction='TB', outformat='svg', show=False):
    lan = Internet('Heimnetz\n192.168.178.0/24', id='lan')
    with Cluster('Supermicro X10DRH-iT (Proxmox VE Host)', graph_attr={'id': 'cluster_pve'}):
        pve_host = ProxmoxVE('PVE Node\n192.168.178.199', id='pve_host')
        vmbr0 = Switch('vmbr0 (WAN/Mgmt)', id='vmbr0')
        vmbr1 = Switch('vmbr1 (10.0.0.1/24)', id='vmbr1')
        with Cluster('VM 400 | CP\n10.0.0.10', graph_attr={'id': 'cluster_cp'}):
            kubelet_cp = Kubelet('kubelet', id='kubelet_cp')
            api = APIServer('kube-apiserver', id='api')
            cm = CM('kube-cm', id='cm')
            sched = Scheduler('kube-sched', id='sched')
            flannel_cp = Server('flannel', id='flannel_cp')
            proxy_cp = KubeProxy('kube-proxy', id='proxy_cp')
        with Cluster('VM 410 | Worker 1\n10.0.0.20', graph_attr={'id': 'cluster_w1'}):
            kubelet_w1 = Kubelet('kubelet', id='kubelet_w1')
            flannel_w1 = Server('flannel', id='flannel_w1')
            proxy_w1 = KubeProxy('kube-proxy', id='proxy_w1')
            dns1 = Coredns('coredns-1\n10.244.0.2', id='dns1')
            dns2 = Coredns('coredns-2\n10.244.0.3', id='dns2')
        with Cluster('VM 411 | Worker 2\n10.0.0.21', graph_attr={'id': 'cluster_w2'}):
            kubelet_w2 = Kubelet('kubelet', id='kubelet_w2')
            flannel_w2 = Server('flannel', id='flannel_w2')
            proxy_w2 = KubeProxy('kube-proxy', id='proxy_w2')

    lan - vmbr0
    vmbr0 - pve_host
    vmbr1 - kubelet_cp
    vmbr1 - kubelet_w1
    vmbr1 - kubelet_w2
    api >> Edge(color='firebrick', style='dashed', constraint='false') >> kubelet_w1
    api >> Edge(color='firebrick', style='dashed', constraint='false') >> kubelet_w2
    kubelet_w1 >> Edge(color='darkgreen', constraint='false') >> dns1
    kubelet_w1 >> Edge(color='darkgreen', constraint='false') >> dns2

embed_images('proxmox_talos_k8s_network.svg')

