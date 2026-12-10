
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "4.7.0"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

resource "docker_network" "monitoring_network" {
  name   = "terraform-monitoring-network"
  driver = "bridge"
}


resource "docker_image" "terraform_nginx" {
  name         = "nginx:alpine"
  keep_locally = true
}

resource "docker_container" "terraform_nginx" {
  name  = "terraform-managed-nginx"
  image = docker_image.terraform_nginx.image_id

  networks_advanced {
    name = docker_network.monitoring_network.name
  }

  ports {
    internal = 80
    external = 8082
  }
}
