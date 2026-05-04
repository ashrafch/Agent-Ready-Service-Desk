import { Button, Group, NumberInput, Paper, SimpleGrid, Table, Text, TextInput, Title } from '@mantine/core';
import { useForm } from '@mantine/form';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function CustomersPage() {
  const queryClient = useQueryClient();
  const customers = useQuery({ queryKey: ['customers'], queryFn: api.customers });
  const form = useForm({
    initialValues: {
      name: '',
      main_contact_name: '',
      main_contact_email: '',
      city: '',
      country: '',
      support_hours_total: 0,
    },
  });
  const createCustomer = useMutation({
    mutationFn: api.createCustomer,
    onSuccess: () => {
      form.reset();
      queryClient.invalidateQueries({ queryKey: ['customers'] });
    },
  });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Customers</Title>
          <Text c="dimmed">Accounts, contacts and support hour packages.</Text>
        </div>
      </div>
      <Paper withBorder p="md" radius="sm" mb="md">
        <form onSubmit={form.onSubmit((values) => createCustomer.mutate(values))}>
          <SimpleGrid cols={{ base: 1, md: 3 }}>
            <TextInput label="Name" required {...form.getInputProps('name')} />
            <TextInput label="Contact" {...form.getInputProps('main_contact_name')} />
            <TextInput label="Email" {...form.getInputProps('main_contact_email')} />
            <TextInput label="City" {...form.getInputProps('city')} />
            <TextInput label="Country" {...form.getInputProps('country')} />
            <NumberInput label="Support hours" min={0} {...form.getInputProps('support_hours_total')} />
          </SimpleGrid>
          <Group justify="flex-end" mt="md">
            <Button type="submit" loading={createCustomer.isPending}>
              Create customer
            </Button>
          </Group>
        </form>
      </Paper>
      <StateView isLoading={customers.isLoading} error={customers.error}>
        <div className="tableWrap">
          <Table striped highlightOnHover>
            <Table.Thead>
              <Table.Tr>
                <Table.Th>Name</Table.Th>
                <Table.Th>Contact</Table.Th>
                <Table.Th>Location</Table.Th>
                <Table.Th>Hours</Table.Th>
              </Table.Tr>
            </Table.Thead>
            <Table.Tbody>
              {customers.data?.map((customer) => (
                <Table.Tr key={customer.id}>
                  <Table.Td>{customer.name}</Table.Td>
                  <Table.Td>{customer.main_contact_name || customer.main_contact_email || '-'}</Table.Td>
                  <Table.Td>{[customer.city, customer.country].filter(Boolean).join(', ') || '-'}</Table.Td>
                  <Table.Td>
                    {customer.support_hours_used} / {customer.support_hours_total} ({customer.support_hours_remaining}{' '}
                    left)
                  </Table.Td>
                </Table.Tr>
              ))}
            </Table.Tbody>
          </Table>
        </div>
      </StateView>
    </>
  );
}
