# Comandos de configuración (según el informe)

Ejecutar en Ubuntu Server con una cuenta administradora. Revisar antes de cambiar la configuración.

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y htop iotop sysstat git curl net-tools nano stress-ng python3 tree
sudo hostnamectl set-hostname so-servidor
sudo nano /etc/hosts
sudo systemctl enable --now ssh
```

Creación de un usuario nuevo (no repetir si ya existe):

```bash
sudo adduser fabricio
sudo usermod -aG sudo fabricio
id fabricio
getent group sudo
```

Verificación inicial:

```bash
hostnamectl
uname -r
lscpu | head -20
free -h
swapon --show
df -h
lsblk
uptime
ps -p 1 -o pid,comm
```

En el anfitrión:

```bash
ssh -p 2222 fabricio@127.0.0.1
```
