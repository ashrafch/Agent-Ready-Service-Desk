import { Button, Group, NumberInput, Paper, SimpleGrid, Table, Text, TextInput, Title } from '@mantine/core';
import { useForm } from '@mantine/form';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function MachinesPage() {
  const queryClient = useQueryClient();
  const machines = useQuery({ queryKey: ['machines'], queryFn: api.machines });
  const form = useForm({
    initialValues: {
      customer_id: 1,
      name: '',
      serial_number: '',
      model: '',
      machine_type: '',
      location: '',
    },
  });
  const createMachine = useMutation({
    mutationFn: api.createMachine,
    onSuccess: () => {
      form.reset();
      queryClient.invalidateQueries({ queryKey: ['machines'] });
    },
  });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Machines</Title>
          <Text c="dimmed">Installed assets linked to customers.</Text>
        </div>
      </div>
      <Paper withBorder p="md" radius="sm" mb="md">
        <form onSubmit={form.onSubmit((values) => createMachine.mutate(values))}>
          <SimpleGrid cols={{ base: 1, md: 3 }}>
            <NumberInput label="Customer ID" min={1} required {...form.getInputProps('customer_id')} />
            <TextInput label="Name" required {...form.getInputProps('name')} />
            <TextInput label="Serial number" {...form.getInputProps('serial_number')} />
            <TextInput label="Model" {...form.getInputProps('model')} />
            <TextInput label="Type" {...form.getInputProps('machine_type')} />
            <TextInput label="Location" {...form.getInputProps('location')} />
          </SimpleGrid>
          <Group justify="flex-end" mt="md">
            <Button type="submit" loading={createMachine.isPending}>
              Create machine
            </Button>
          </Group>
        </form>
      </Paper>
      <StateView isLoading={machines.isLoading} error={machines.error}>
        <div className="tableWrap">
          <Table striped highlightOnHover>
            <Table.Thead>
              <Table.Tr>
                <Table.Th>Name</Table.Th>
                <Table.Th>Customer</Table.Th>
                <Table.Th>Serial</Table.Th>
                <Table.Th>Model</Table.Th>
                <Table.Th>Location</Table.Th>
              </Table.Tr>
            </Table.Thead>
            <Table.Tbody>
              {machines.data?.map((machine) => (
                <Table.Tr key={machine.id}>
                  <Table.Td>{machine.name}</Table.Td>
                  <Table.Td>{machine.customer_id}</Table.Td>
                  <Table.Td>{machine.serial_number || '-'}</Table.Td>
                  <Table.Td>{machine.model || '-'}</Table.Td>
                  <Table.Td>{machine.location || '-'}</Table.Td>
                </Table.Tr>
              ))}
            </Table.Tbody>
          </Table>
        </div>
      </StateView>
    </>
  );
}
