Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/jammy64"
  config.vm.hostname = "infra-node"

  config.vm.network "forwarded_port",
    guest: 80,
    host: 8080,
    auto_correct: true

  config.vm.network "forwarded_port",
    guest: 5000,
    host: 5000,
    auto_correct: true

  config.vm.provider "virtualbox" do |vb|
    vb.name = "Infrastructure-HA-Node"
    vb.memory = 2048
    vb.cpus = 1
  end
end