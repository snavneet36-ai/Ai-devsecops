module "resource_group" {

  source = "./modules/resource_group"

  resource_group_name = var.resource_group_name

  location = var.location
}

module "network" {

  source = "./modules/network"

  resource_group_name = module.resource_group.resource_group_name

  location = module.resource_group.location

  vnet_name = var.vnet_name

  subnet_name = var.subnet_name
}

module "nsg" {

  source = "./modules/nsg"

  resource_group_name = module.resource_group.resource_group_name

  location = module.resource_group.location

  nsg_name = var.nsg_name
}